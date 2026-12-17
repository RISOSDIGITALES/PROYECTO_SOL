"""Ítem 842 (17-dic): Community AI entiende las etiquetas mal escritas o traducidas por la IA («RESPUE», «RESPONSE», «INTENT»).
Solo actúa si la etiqueta exacta no aparece; la respuesta sigue pasando por los controles de precios, promesas y enlaces.
Uso: python parche_etiquetas_community.py preparar | aplicar  (preparar respalda en respaldos-locales/ y no toca n8n)
"""
import json, sys, os, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
WID, NODO = '62tIvF0snsrMj0sM', '🔍 Parsear Respuesta Community AI'
def api(m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + WID, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
antes, desp = (os.path.join(RES, f'community-ai-{x}-etiquetas-2026-12-17.json') for x in ('antes', 'despues'))
def cod(w): return next(n for n in w['nodes'] if n['name'] == NODO)['parameters']
VAR = r"""// 17-dic (ítem 842): al contestar en otro idioma, la IA a veces escribe mal o traduce las etiquetas («RESPUE», «INTENT»).
// Solo se usa si la etiqueta exacta no está: una línea que empiece con una variante conocida y dos puntos.
const VARIANTES = { INTENCION: /^INTEN[A-Z]{0,6}$/, RESPUESTA: /^(RESP[A-Z]{0,6}|ANSWER|REPLY|MENSAJE|MESSAGE)$/, LEAD: /^(CLASIFICACION|CLASSIFICATION)$/, PREGUNTA: /^(PREG[A-Z]{0,6}|QUESTION)$/ };
const porVariante = (clave) => {
  const re = VARIANTES[clave];
  if (!re) return '';
  if (enJson) { const k = Object.keys(enJson).find(k => re.test(k) && enJson[k]); if (k) return enJson[k]; }
  for (const linea of texto.split('\n')) {
    const m = linea.match(/^[\s*_#>-]*([A-Za-zÀ-ÿ]{4,15})[\s*_]*:[\s*_]*(\S.*)$/);
    if (m && re.test(sinTildes(m[1]))) return m[2].replace(/[\s*_]+$/, '').trim();
  }
  return '';
};
"""
if sys.argv[1] == 'preparar':
    w = api(); json.dump(w, open(antes, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    p = cod(w); c = p['jsCode'].replace('\r\n', '\n'); assert 'porVariante' not in c
    for a, b in (("const get = (label) => {", VAR + "const get = (label) => {"),
                 ("  return (match?.[1] || '').trim();\n};", "  return (match?.[1] || '').trim() || porVariante(sinTildes(label.replace('[OÓ]', 'O')));\n};"),
                 ("/caliente/.test(leadCrudo)", "/caliente|\\bhot\\b/.test(leadCrudo)"), ("/tibio/.test(leadCrudo)", "/tibio|\\bwarm\\b/.test(leadCrudo)")):
        assert c.count(a) == 1, a; c = c.replace(a, b)
    p['jsCode'] = c; json.dump(w, open(desp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('preparado', w['active'])
else:
    a, d = json.load(open(antes, encoding='utf-8')), json.load(open(desp, encoding='utf-8')); v = api(); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
    ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
    api('PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api()
    print('aplicado activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones iguales:', v['connections'] == a['connections'], 'settings iguales:', v['settings'] == a['settings'], 'vivo = probado:', cod(v)['jsCode'] == cod(d)['jsCode'])
