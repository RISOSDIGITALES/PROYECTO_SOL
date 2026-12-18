"""18-dic (ítem 862): el seguimiento automático de las 23 h sale en el idioma del cliente.
Antes salía siempre el texto de la empresa (en español) aunque el cliente hubiera escrito en inglés.
- Sales AI (plataforma): guarda en datos_calificacion.idioma lo que ya detecta «🌐 Detectar Idioma» (solo si está
  seguro), y el seguimiento usa msg_followup_24h_en si la empresa lo tiene; si no, y el texto de la empresa está en
  español, un texto genérico en inglés.
- Marco (solo CE): ya guarda idioma; si es inglés, manda la versión en inglés del texto de CE (o msg_followup_24h_en).
Uso: python parche_seguimiento_idioma.py preparar|aplicar   (respalda en respaldos-locales/; preparar no toca n8n)"""
import json, sys, os, subprocess, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales'); ET = 'seguimiento-idioma-2026-12-18'
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())

SALES_HELPER = (
  "// 18-dic (ítem 862): el seguimiento sale en el idioma del cliente (datos_calificacion.idioma, que guarda la\n"
  "// conversación). Si es inglés: el texto en inglés de la empresa, o uno genérico si el de la empresa está en español.\n"
  "const PARECE_ES = /\\b(hola|necesitas|ayuda|estamos|seguimos|quer[ií]a|a[uú]n|cotiz\\w*)\\b/i;\n"
  "function elegirSeguimiento(cfg, dc) {\n"
  "  const base = cfg.msg_followup_24h || 'Hola 👋 ¿Sigues necesitando ayuda? Aquí estamos para asistirte.';\n"
  "  if (!dc || dc.idioma !== 'inglés') return base;\n"
  "  if (cfg.msg_followup_24h_en) return cfg.msg_followup_24h_en;\n"
  "  return PARECE_ES.test(base) ? \"Hi 👋 Do you still need help? We're here to assist you.\" : base;\n"
  "}\n"
  "const now = new Date();\n")
MARCO_HELPER = (
  "// 18-dic (ítem 862): si el cliente escribió en inglés, el seguimiento va en inglés (versión del texto de CE;\n"
  "// si en G54 se carga msg_followup_24h_en, se usa ese). Si cambia el texto de CE en G54, actualizar este también.\n"
  "const msgEn = dc => (dc && dc.idioma === 'inglés') ? \"Hi 👋 just checking in to see if you still need help with your crating. We're available to quote you in minutes.\" : null;\n"
  "const now = new Date();\n")
MARCO_MSG_VIEJO = "$('📊 Config para Follow-up').item.json.msg_followup_24h"
MARCO_MSG_NUEVO = ("($('🔧 Procesar Follow-ups').item.json.msg_en ? ($('📊 Config para Follow-up').item.json.msg_followup_24h_en || "
                   "$('🔧 Procesar Follow-ups').item.json.msg_en) : $('📊 Config para Follow-up').item.json.msg_followup_24h)")

# (flujo, id, [(nodo, viejo, nuevo, veces)])  — veces = apariciones esperadas en el nodo (en cualquier campo de texto)
CAMBIOS = {
  'sales-ai': ('otycsrxrMEMuxuwD', [
    ('🔧 Procesar Follow-ups', "const now = new Date();\n", SALES_HELPER, 1),
    ('🔧 Procesar Follow-ups', "      msg_followup_24h: waConfig.msg_followup_24h || 'Hola 👋 ¿Sigues necesitando ayuda? Aquí estamos para asistirte.',\n",
                               "      msg_followup_24h: elegirSeguimiento(waConfig, dc),\n", 1),
    ('🔍 Parsear Respuesta IA', "const mensaje = result.mensaje || '';\n",
     "// 18-dic (ítem 862): se guarda el idioma del cliente (solo si la detección está segura) para el seguimiento de 23 h.\n"
     "try { const _id = $('🌐 Detectar Idioma').first().json.idioma_detectado; if (_id === 'inglés' || _id === 'español') datosMerged.idioma = _id; } catch (e) {}\n"
     "const mensaje = result.mensaje || '';\n", 1),
  ]),
  'marco': ('zAhV8gEsXD8dCrXq', [
    ('🔧 Procesar Follow-ups', "const now = new Date();\n", MARCO_HELPER, 1),
    ('🔧 Procesar Follow-ups', "      canal: 'whatsapp',\n      datosCalificacionActuales: dc\n",
                               "      canal: 'whatsapp',\n      msg_en: msgEn(dc),\n      datosCalificacionActuales: dc\n", 1),
    ('🔧 Procesar Follow-ups', "    canal: 'telegram', telegramConversationId: conv.id, datosCalificacionActuales: dc\n",
                               "    canal: 'telegram', telegramConversationId: conv.id, msg_en: msgEn(dc), datosCalificacionActuales: dc\n", 1),
    ('📤 Enviar Follow-up WhatsApp', MARCO_MSG_VIEJO, MARCO_MSG_NUEVO, 1),
    ('📤 Enviar Follow-up Telegram', MARCO_MSG_VIEJO, MARCO_MSG_NUEVO, 1),
    ('🔄 Marcar 23h Enviado', MARCO_MSG_VIEJO, MARCO_MSG_NUEVO, 1),
  ]),
}

def reemplazar(obj, viejo, nuevo):
    """Reemplaza en todos los textos del objeto; devuelve (objeto, apariciones)."""
    if isinstance(obj, str): return obj.replace(viejo, nuevo), obj.count(viejo)
    if isinstance(obj, list):
        r = [reemplazar(x, viejo, nuevo) for x in obj]; return [x for x, _ in r], sum(c for _, c in r)
    if isinstance(obj, dict):
        r = {k: reemplazar(v, viejo, nuevo) for k, v in obj.items()}; return {k: v for k, (v, _) in r.items()}, sum(c for _, c in r.values())
    return obj, 0

def api(wid, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
ruta = lambda f, x: os.path.join(RES, f'{f}-{x}-{ET}.json')
for f, (wid, reemplazos) in CAMBIOS.items():
    if sys.argv[1] == 'preparar':
        w = api(wid); json.dump(w, open(ruta(f, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False)
        for nodo, viejo, nuevo, veces in reemplazos:
            n = next(n for n in w['nodes'] if n['name'] == nodo)
            n['parameters'], c = reemplazar(n['parameters'], viejo, nuevo); assert c == veces, (f, nodo, viejo[:50], c)
        for n in w['nodes']:
            c = n['parameters'].get('jsCode')
            if c and n['name'] in {r[0] for r in reemplazos}:
                p = ruta(f, 'nodo') + '.js'; open(p, 'w', encoding='utf-8').write('async function x(){' + c + '\n}'); subprocess.run(['node', '--check', p], check=True); os.remove(p)
        json.dump(w, open(ruta(f, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False)
        print('preparado', f, w['active'])
    else:
        a, d = (json.load(open(ruta(f, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(wid); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(wid)
        print(f, 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones:', v['connections'] == a['connections'], 'vivo=probado:', v['nodes'] == d['nodes'])
