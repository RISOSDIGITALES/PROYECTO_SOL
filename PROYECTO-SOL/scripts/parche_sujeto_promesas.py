"""Ítem 843 (17-dic): Content AI y Reels AI frenan también «Our same-day delivery guarantees…» (la entrega va ANTES del verbo)
y «never miss a shipping window». Antes solo miraban lo que venía después de «garantiza».
Uso: python parche_sujeto_promesas.py preparar | aplicar  (preparar respalda en respaldos-locales/ y no toca n8n)
"""
import json, sys, os, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
FLUJOS = {'content-ai': 'wyO1f93A66imn9qw', 'reels-ai': 'Xqb5sXsFDRz0Diys'}; NODOS = ('🛡️ Revisar Promesas', '🛡️ Revisar Corrección')
def api(wid, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
ruta = lambda f, x: os.path.join(RES, f'{f}-{x}-sujeto-2026-12-17.json')
VIEJO = r"const trozos = (t) => t.match(/\b(?:garant(?:[ií]a|iz)|guarant(?:ee|y)|warrant(?:y|ies)|money[- ]back)[^.\n]*/gi) || [];"
NUEVO = r"""// 17-dic (ítem 843): si la entrega va antes del verbo («our same-day delivery guarantees…»), también cuenta como tema.
  const sujeto = (antes, g) => { const s = antes.replace(/(\b(?:in|from|en|desde|de)\s+[^,.\n]{2,40}),(\s*[A-Z]\w+(?:\s[A-Z]\w+)?\s*)$/, '$1$2').split(/[.,;:!?\n]/).pop(); // solo la misma parte de la oración («Miami, Florida» no la corta)
    if (/\b(?:and|y|e|or|o|we|to|para)\s*$/i.test(s) || /ISPM|\bnormas?\b|certific|complian|cumpl/i.test(g)) return ''; // «…delivery and guarantee X» habla de X
    return (s.match(/\b(?:same[- ]day|delivery|deliveries|turnaround|entregas?|mismo d[ií]a)\b/i) || [''])[0]; };
  const trozos = (t) => [...t.matchAll(/\b(?:garant(?:[ií]a|iz)|guarant(?:ee|y)|warrant(?:y|ies)|money[- ]back)[^.\n]*/gi)].map(m => (sujeto(t.slice(Math.max(0, m.index - 150), m.index), m[0]) + ' ' + m[0]).trim());"""
CAMBIOS = ((VIEJO, NUEVO), (r"[^.]{0,20}\bdeadlines?\b", r"[^.]{0,20}\b(?:deadlines?|windows?|cut-?offs?|ship dates?)\b"))
for f, wid in FLUJOS.items():
    if sys.argv[1] == 'preparar':
        w = api(wid); json.dump(w, open(ruta(f, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        for n in [n for n in w['nodes'] if n['name'] in NODOS]:
            c = n['parameters']['jsCode']; assert 'sujeto' not in c
            for a, b in CAMBIOS: assert c.count(a) == 1, (f, n['name'], a); c = c.replace(a, b)
            n['parameters']['jsCode'] = c
        json.dump(w, open(ruta(f, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('preparado', f, 'activo', w['active'])
    else:
        a, d = (json.load(open(ruta(f, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(wid); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(wid)
        print(f, 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones iguales:', v['connections'] == a['connections'], 'settings iguales:', v['settings'] == a['settings'], 'vivo = probado:', v['nodes'] == d['nodes'])
