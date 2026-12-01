"""Prueba (1-dic, ítem 740) del parche «¿cómo nos conociste?» sin tocar producción ni clientes: copia temporal del
03 Generador IA con el parche + flujo temporal con webhook que la llama con conversaciones armadas a mano (sin
WhatsApp, sin CRM). Usa Groq (gratis). Al final borra los dos flujos temporales.
Uso: python prueba_marco_como_nos_conocio.py
"""
import json, time, urllib.request, uuid
import parche_marco_como_nos_conocio as P

nid = lambda: str(uuid.uuid4())
g = P.req('GET', f'/workflows/{P.GEN}')
assert P.parchar_generador(g)
copia = P.req('POST', '/workflows', {'name': '[PRUEBA TEMPORAL] 03 Generador IA — cómo nos conoció', 'nodes': g['nodes'],
                                      'connections': g['connections'], 'settings': {'executionOrder': 'v1'}})
path = 'prueba-marco-origen-' + uuid.uuid4().hex[:8]
flujo = {'name': '[PRUEBA TEMPORAL] Marco — cómo nos conoció', 'settings': {'executionOrder': 'v1'}, 'nodes': [
    {'id': nid(), 'name': 'Webhook', 'type': 'n8n-nodes-base.webhook', 'typeVersion': 2, 'position': [0, 0], 'webhookId': nid(),
     'parameters': {'httpMethod': 'POST', 'path': path, 'responseMode': 'lastNode', 'options': {}}},
    {'id': nid(), 'name': 'Ctx', 'type': 'n8n-nodes-base.code', 'typeVersion': 2, 'position': [200, 0],
     'parameters': {'jsCode': 'return [{ json: $input.first().json.body }];'}},
    {'id': nid(), 'name': '03', 'type': 'n8n-nodes-base.executeWorkflow', 'typeVersion': 1, 'position': [400, 0],
     'parameters': {'source': 'database', 'workflowId': copia['id'], 'mode': 'once', 'inputData': '={{ [{ json: $json }] }}'}}],
    'connections': {'Webhook': {'main': [[{'node': 'Ctx', 'type': 'main', 'index': 0}]]}, 'Ctx': {'main': [[{'node': '03', 'type': 'main', 'index': 0}]]}}}
t = P.req('POST', '/workflows', flujo)

SIS = ('Eres Marco, asistente virtual de Crating Express. Responde SOLO JSON: {"mensaje": "...", "datos_actualizados": {}}. '
       'Ya se le dio al cliente el precio estimado y se le preguntó si quiere la cotización formal por correo.')
BASE = {'proximoPaso': 'POST_COTIZACION', 'idiomaConversacion': 'español', 'leadId': 'recPRUEBA', 'cotizacionEnviada': True,
        'sistemaIA': SIS, 'historial': 'Marco: ¿Quieres que te enviemos la cotización formal a tu correo?'}
DATOS = {'nombre_cliente': 'Diego Prueba', 'producto': 'TV', 'medidas': '62x10x36', 'correo_contacto': 'x@x.com',
         'tipo_cajon': 'cajones_cerrados', 'proteccion_extra': False, 'fecha': 'viernes', 'tipo_flujo': 'cotizacion', 'cotizacion_enviada': True}
CASOS = [
    ('1 acepta', {'texto': 'Sí, envíenmela por favor', 'estado': 'Calificado', 'datosRecolectados': dict(DATOS)}),
    ('2 contesta Google', {'texto': 'Por Google, buscando cajas en Doral', 'estado': 'Vendedor notificado',
                           'datosRecolectados': dict(DATOS, vendedor_notificado=True, pregunta_origen=True)}),
    ('3 solo gracias', {'texto': 'gracias!', 'estado': 'Vendedor notificado',
                        'datosRecolectados': dict(DATOS, vendedor_notificado=True, pregunta_origen=True)}),
    ('4 en inglés, forwarder', {'texto': 'my freight forwarder told me', 'estado': 'Vendedor notificado', 'idiomaConversacion': 'inglés',
                                'datosRecolectados': dict(DATOS, vendedor_notificado=True, pregunta_origen=True)}),
]
try:
    try:
        P.req('POST', f"/workflows/{copia['id']}/activate")
        P.req('POST', f"/workflows/{t['id']}/activate"); time.sleep(3)
    except urllib.error.HTTPError as e:
        print('activar:', e.read().decode()[:500]); raise
    for nombre, caso in CASOS:
        cuerpo = dict(BASE, **caso)
        cuerpo['usuarioIA'] = 'Cliente: ' + caso['texto']
        r = urllib.request.Request('https://n8n.mdarthurdigital.com/webhook/' + path, method='POST',
                                   headers={'Content-Type': 'application/json'}, data=json.dumps(cuerpo).encode())
        out = json.load(urllib.request.urlopen(r, timeout=200))
        d = out.get('datosRecolectados') or {}
        print(f'\n=== {nombre} ===\nmensaje: {out.get("mensaje")}\nclasificacion: {out.get("clasificacion")} | pregunta_origen: {d.get("pregunta_origen")}'
              f' | como_nos_conocio: {d.get("como_nos_conocio")} | canal: {d.get("como_nos_conocio_canal")} | origenCapturado: {out.get("origenCapturado")}')
finally:
    for wid in (t['id'], copia['id']):
        try: P.req('POST', f'/workflows/{wid}/deactivate')
        except Exception: pass
        P.req('DELETE', f'/workflows/{wid}')
    print('\nflujos temporales borrados')
