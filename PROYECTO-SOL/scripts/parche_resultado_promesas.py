"""Ítem 846 (17-dic): Content AI y Reels AI frenan también prometer cómo o cuándo llega algo con otras palabras
(«para que tu carga llegue segura y a tiempo», «our same-day delivery ensures…») y se les pide no escribirlo.
Uso: python parche_resultado_promesas.py preparar | aplicar  (preparar respalda en respaldos-locales/ y no toca n8n)
"""
import json, sys, os, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
FLUJOS = {'content-ai': 'wyO1f93A66imn9qw', 'reels-ai': 'Xqb5sXsFDRz0Diys'}
def api(wid, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
ruta = lambda f, x: os.path.join(RES, f'{f}-{x}-resultado-2026-12-17.json')
ANCLA = "  const grupos = [\n"
NUEVO = r"""  // 17-dic (ítem 846): prometer el resultado del viaje con otras palabras («para que tu carga llegue segura y a tiempo»,
  // «our same-day delivery ensures…»). La empresa no controla cuándo ni cómo llega: solo vale si sus datos lo dicen.
  const TARDE = /on[- ]time|\btimely\b|\bsafe arrivals?\b|llegada segura|on schedule|without (?:any )?(?:delays?|issues?|setbacks?|surprises)|no delays|a tiempo|puntual|sin (?:\w+ )?(?:demoras?|retrasos?|atrasos?|contratiempos|sorpresas|problemas)/i;
  const SANO = /\bsafe(?:ly)?\b|\bsecurely\b|\bintact\w*|undamaged|without (?:any )?damage|perfect condition|\bprotected\b|\bsegur[oa]s?\b|\bproteg\w+|sin (?:\w+ )?daños?|perfect[oa]s? (?:condiciones|estado)/i;
  const SUAVE = /\b(?:help\w*|ayud\w*|contribu\w*|how to|c[oó]mo|wants?|needs?|quier\w*|quer[eé]\w*|necesit\w*|if|whether|when|si|cuando|no|not|never|nunca)\b|n't\b/i; // consejo, deseo, condición o negación: no es promesa
  const resultado = (f) => { const r = new Set(); if (/\?\s*$/.test(f)) return r;
    const ver = (m, solo) => { const antes = f.slice(Math.max(0, m.index - 45), m.index).split(/[.,;:!¡¿\n]/).pop(); if (SUAVE.test(antes) || /\b(?:no|not|never|nunca)\b/i.test(m[0].slice(0, 70))) return;
      if (TARDE.test(m[0])) r.add('que todo saldrá a tiempo o sin problemas'); if (!solo && SANO.test(m[0])) r.add('que llegará sin daños'); };
    for (const m of f.matchAll(/\bque\b[^.;:!?]{0,60}?\bll(?:egu(?:e|en)\b|egan?\b|egar[aá]n?)[^.;:!?]{0,80}/gi)) ver(m);
    for (const m of f.matchAll(/\b(?:arrives?|arriving|reach(?:es)?(?! (?:us|out)\b))\b[^.;:!?]{0,80}/gi)) if (!/\byou(?:'ll| will| can)?\s*$/i.test(f.slice(0, m.index))) ver(m);
    for (const m of f.matchAll(/\b(?:ensur|assur|asegur)\w*[^.;:!?]{0,110}/gi)) { ver(m, true);
      if (/same[- ]day|mismo d[ií]a|turnaround/i.test(sujeto(f.slice(Math.max(0, m.index - 150), m.index), m[0]))) r.add('que todo saldrá a tiempo o sin problemas'); }
    return r; };
  const enDatosRes = new Set(datos.split(/(?<=[.!?])\s+|\n+/).flatMap(d => [...resultado(d)]));
""" + ANCLA
L1 = "      const gar = garantiaMala(f); if (gar) por.unshift(gar);\n"
EJ = "pasa a «We offer same-day delivery».\n"
REGLA = "llegue seguro, a tiempo o sin demoras. Decí lo que la empresa hace («protege tu carga durante el transporte»), no cómo va a salir."
CAMBIOS = {
 '🛡️ Revisar Promesas': ((ANCLA, NUEVO), (L1, L1 + "      for (const x of resultado(f)) if (!enDatosRes.has(x)) por.push(x);\n"), (EJ, EJ + "- Si promete cómo o cuándo va a llegar algo, decí en su lugar lo que hace la empresa. Ejemplo: «diseñamos cajas a medida para que tu carga llegue segura y a tiempo» pasa a «diseñamos cajas a medida para proteger tu carga durante el transporte».\n")),
 '🛡️ Revisar Corrección': ((ANCLA, NUEVO), (L1, L1 + "      for (const x of resultado(f)) if (!enDatosRes.has(x)) por.push(x);\n")),
 '🔧 Armar Prompt del Post': (("- No menciones características de ubicación", "- NUNCA prometas el resultado de algo que la empresa no controla, como que un envío " + REGLA + "\n- No menciones características de ubicación"),),
 '🎬 Preparar Reel': (("NUNCA inventes precios, plazos, cifras ni clientes. ", "NUNCA inventes precios, plazos, cifras ni clientes. NUNCA prometas que un envío " + REGLA + " "),),
}
for f, wid in FLUJOS.items():
    if sys.argv[1] == 'preparar':
        w = api(wid); json.dump(w, open(ruta(f, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        for n in [n for n in w['nodes'] if n['name'] in CAMBIOS]:
            c = n['parameters']['jsCode']; assert 'enDatosRes' not in c
            for a, b in CAMBIOS[n['name']]: assert c.count(a) == 1, (f, n['name'], a); c = c.replace(a, b)
            n['parameters']['jsCode'] = c
        json.dump(w, open(ruta(f, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('preparado', f, 'activo', w['active'])
    else:
        a, d = (json.load(open(ruta(f, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(wid); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(wid)
        print(f, 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones iguales:', v['connections'] == a['connections'], 'settings iguales:', v['settings'] == a['settings'], 'vivo = probado:', v['nodes'] == d['nodes'])
