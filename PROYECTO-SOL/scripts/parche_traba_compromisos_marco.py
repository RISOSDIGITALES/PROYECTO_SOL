"""Ítem 836 (16-dic): devoluciones, seguro y miedo a daños en «🔍 Parsear Respuesta IA» del 03 de Marco.
Uso: python parche_traba_compromisos_marco.py preparar | aplicar  (preparar respalda en respaldos-locales/ y no toca n8n)
"""
import json, sys, os, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
NODO = '🔍 Parsear Respuesta IA'
def api(p, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows' + p, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
antes, desp = (os.path.join(RES, f'marco-03-{x}-compromisos-2026-12-16.json') for x in ('antes', 'despues'))
def codigo(w): return next(n for n in w['nodes'] if n['name'] == NODO)
if sys.argv[1] == 'preparar':
    c = [w for w in api('?limit=250')['data'] if '03' in w['name'] and 'Generador' in w['name']]; assert len(c) == 1, [w['name'] for w in c]
    w = api('/' + c[0]['id']); json.dump(w, open(antes, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n = codigo(w); js = n['parameters']['jsCode'].replace('\r\n', '\n'); assert 'trabaCompromisos' not in js
    a = 'const consultaEscalada = aiData.escalada === true && !ctx.escaladaEnviada;'; assert js.count(a) == 1
    f = open(os.path.join(AQUI, 'traba_compromisos_marco.js'), encoding='utf-8').read().strip()
    n['parameters']['jsCode'] = js.replace(a, f + """
let compromisoQuitado = null;
{
  const u = String(ctx.usuarioIA || ''), i = u.indexOf('PREGUNTAS FRECUENTES'), j = u.indexOf('MENSAJE ACTUAL DEL CLIENTE');
  const rc = trabaCompromisos(mensaje, {
    texto: ctx.texto, isEN: (ctx.idiomaConversacion || 'español') === 'inglés',
    datosEmpresa: String(ctx.sistemaIA || '') + '\\n' + (i >= 0 && j > i ? u.slice(i, j) : ''),
    faltaCorreo: !datosRecolectados.correo_contacto, enCotizacion: datosRecolectados.tipo_flujo === 'cotizacion' });
  if (rc.motivo) { mensaje = rc.msg; compromisoQuitado = rc.motivo; if (rc.escalar) aiData.escalada = true; }
}

""" + a)
    assert n['parameters']['jsCode'].count('  precioInventadoQuitado,\n') == 1
    n['parameters']['jsCode'] = n['parameters']['jsCode'].replace('  precioInventadoQuitado,\n', '  precioInventadoQuitado,\n  compromisoQuitado,\n')
    json.dump(w, open(desp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('preparado', w['name'], w['id'], w['active'], len(w['nodes']))
else:
    a, d = json.load(open(antes, encoding='utf-8')), json.load(open(desp, encoding='utf-8')); v = api('/' + a['id'])
    assert v['versionId'] == a['versionId'], 'cambió desde preparar'
    ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
    api('/' + a['id'], 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}})
    v = api('/' + a['id'])
    print('aplicado', v['name'], 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones iguales:', v['connections'] == a['connections'], 'settings iguales:', v['settings'] == a['settings'], 'vivo = probado:', codigo(v)['parameters']['jsCode'] == codigo(d)['parameters']['jsCode'])
