"""Ítem 847 (17-dic): el Vigía de Modelos de IA también revisa OpenAI (respaldos, imágenes y la voz de Marco en VAPI).
Lee la página pública de OpenAI con las fechas de apagado (sin clave ni costo) y avisa desde 60 días antes.
Uso: python parche_vigia_openai.py preparar | probar | aplicar
"""
import json, sys, os, time, uuid, urllib.request, urllib.error
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales'); WID = 'DMQYuhLY09EZfoE4'
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
N = 'https://n8n.mdarthurdigital.com'
def req(u, m='GET', b=None):
    r = urllib.request.Request(u, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=180).read() or b'{}')
api = lambda p, m='GET', b=None: req(N + '/api/v1/workflows' + p, m, b)
ruta = lambda x: os.path.join(RES, f'vigia-modelos-{x}-2026-12-17.json')
NODO = '📋 OpenAI: fechas de apagado'
USO = [("const usos = { groq: {}, openrouter: {}, zhipu: {} };", "const usos = { groq: {}, openrouter: {}, zhipu: {}, openai: {} };"),
 ("    // Cualquier otro nombre de modelo escrito", "    for (const [, m] of t.matchAll(/[\"'`]((?:gpt-(?!oss)|tts-|whisper-1|o\\d)[\\w.-]*)[\"'`]/g)) sumar('openai', m, w.name);\n    // Cualquier otro nombre de modelo escrito"),
 ("// La voz de Marco (VAPI) usa gpt-4.1-mini de OpenAI desde el 15-dic: este vigía no revisa OpenAI.", "// Modelos que se usan fuera de n8n: si se cambian allá, actualizarlos acá a mano.\nfor (const [prov, m, donde] of [['openai', 'gpt-4.1-mini', 'la voz de Marco por teléfono (VAPI)']]) sumar(prov, m, donde);")]
COMP = [("if (!problemas.length && !sinRevisar.length) return [];", """// OpenAI publica la fecha de apagado de cada modelo: se avisa desde 60 días antes.
const filas = String($('""" + NODO + """').first().json.data || '').split('\\n').filter(l => /^\\|\\s*\\**\\s*[A-Z][a-z]{2} \\d{1,2}, \\d{4}/.test(l)).map(l => l.split('|'));
if (filas.length < 10) sinRevisar.push('OpenAI (no se pudo leer su página de fechas)');
const porApagarse = [];
for (const [m, fl] of Object.entries(usos.openai)) {
  const f = filas.find(x => (x[2] || '').includes('`' + m + '`')); if (!f) continue;
  const fecha = f[1].replace(/\\*/g, '').trim(), dias = Math.ceil((Date.parse(fecha + ' 00:00 UTC') - Date.now()) / 864e5);
  if (dias <= 60) porApagarse.push({ m, fl, fecha, dias });
}
if (!problemas.length && !sinRevisar.length && !porApagarse.length) return [];"""),
 ("if (sinRevisar.length) texto +=", """if (porApagarse.length) texto += (texto ? '\\n\\n' : '') + '⏳ Modelos de OpenAI con fecha de apagado:\\n' + porApagarse.map(p => `\\n• ${p.m}: ${p.dias > 0 ? 'se apaga el ' + p.fecha + ' (faltan ' + p.dias + ' días)' : 'apagado desde el ' + p.fecha}\\n  Lo usan: ${p.fl.join(', ')}`).join('\\n');
if (sinRevisar.length) texto +="""), ("problemas: problemas.length }", "problemas: problemas.length + porApagarse.length }")]
m = sys.argv[1]
if m == 'preparar':
    w = api('/' + WID); json.dump(w, open(ruta('antes'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); P = {n['name']: n for n in w['nodes']}; assert NODO not in P
    for nodo, cs in (('🔎 Modelos en uso', USO), ('⚖️ Comparar', COMP)):
        for a, b in cs: c = P[nodo]['parameters']['jsCode']; assert c.count(a) == 1, a; P[nodo]['parameters']['jsCode'] = c.replace(a, b)
    w['nodes'].append({'id': str(uuid.uuid4()), 'name': NODO, 'type': 'n8n-nodes-base.httpRequest', 'typeVersion': 4.2, 'position': [990, -180], 'onError': 'continueRegularOutput', 'parameters': {'url': 'https://developers.openai.com/api/docs/deprecations.md', 'options': {'timeout': 30000, 'response': {'response': {'responseFormat': 'text', 'neverError': True}}}}})
    cx = w['connections']; sig = cx['📋 OpenRouter: modelos vigentes']; cx[NODO] = sig; cx['📋 OpenRouter: modelos vigentes'] = {'main': [[{'node': NODO, 'type': 'main', 'index': 0}]]}
    json.dump(w, open(ruta('despues'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('preparado, activo', w['active'])
d = json.load(open(ruta('despues'), encoding='utf-8'))
if m == 'probar':  # copia temporal sin avisos, con webhook, que devuelve el texto del aviso
    path = uuid.uuid4().hex; no = ('⏰ Lunes 8:00 (Miami)', '📲 Aviso por Telegram', '📧 Aviso por correo')
    cx = {k: v for k, v in d['connections'].items() if k not in no and k != '⚖️ Comparar'}; cx['W'] = d['connections']['⏰ Lunes 8:00 (Miami)']
    ns = [n for n in d['nodes'] if n['name'] not in no] + [{'id': 'w', 'name': 'W', 'type': 'n8n-nodes-base.webhook', 'typeVersion': 2, 'position': [0, 0], 'webhookId': str(uuid.uuid4()), 'parameters': {'path': path, 'responseMode': 'lastNode', 'options': {}}}]
    if len(sys.argv) > 2: next(n for n in ns if n['name'] == NODO)['parameters']['url'] = 'https://developers.openai.com/no-existe-' + path
    t = api('', 'POST', {'name': 'TEMP vigia', 'nodes': ns, 'connections': cx, 'settings': {'executionOrder': 'v1'}})
    try:
        api(f"/{t['id']}/activate", 'POST'); time.sleep(6); r = req(f'{N}/webhook/{path}'); print((r[0] if isinstance(r, list) and r else r).get('texto', r))
    finally:
        api(f"/{t['id']}/deactivate", 'POST')
        for _ in range(8):
            time.sleep(5)
            try: api(f"/{t['id']}", 'DELETE'); print('temporal borrado'); break
            except urllib.error.HTTPError as e: print('reintento', e.code)
if m == 'aplicar':
    a = json.load(open(ruta('antes'), encoding='utf-8')); v = api('/' + WID); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
    api('/' + WID, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ('executionOrder', 'errorWorkflow', 'timezone')}}); v = api('/' + WID)
    print('activo', v['active'], 'nodos', len(v['nodes']), 'vivo = probado', v['nodes'] == d['nodes'] and v['connections'] == d['connections'], 'settings', v['settings'] == a['settings'])
