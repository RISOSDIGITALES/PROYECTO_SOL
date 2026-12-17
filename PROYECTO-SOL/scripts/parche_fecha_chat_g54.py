"""Ítem 855 (17-dic): Sales AI y Community AI no aseguran una fecha concreta («estará lista el viernes»).
Reemplaza la función de promesas viva por la nueva. Uso: python parche_fecha_chat_g54.py preparar | aplicar"""
import json, sys, os, subprocess, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
F = {'community-ai': ('62tIvF0snsrMj0sM', '🔍 Parsear Respuesta Community AI'), 'sales-ai': ('otycsrxrMEMuxuwD', '🔍 Parsear Respuesta IA')}
SRC = os.path.join(AQUI, 'traba_promesas_g54.js')
TIPO = r"""    // 17-dic (ítem 855): asegurar una fecha concreta. Con condición («si confirmas», «depende») o si es una cotización, pasa.
    'una fecha': /(?:\b(?:podemos|tendremos|tendr[aá]s|estar[aá]n?|te (?:lo |la |los |las )?tenemos|we can|we will|we'll|will|it'll|you'll)(?![\wáéíóú])[^.!?]{0,60}?(?:\blist[oa]s?\b|\bentreg\w*|\bready\b|\bdeliver\w*|\bdone\b|\bfinished\b|\barrive\b)|\b(?:(?:te|se) (?:lo |la |los |las )?(?:entregamos|entregar?emos|llevamos)|entregaremos|llegar[aá]n?)(?![\wáéíóú]))[^.!?]{0,30}?\b(?:hoy|ma[ñn]ana|lunes|martes|mi[eé]rcoles|jueves|viernes|s[aá]bado|domingo|today|tomorrow|(?:mon|tues|wednes|thurs|fri|satur|sun)day)\b/gi,
"""
EXC = r"""  // Una fecha con condición no es una promesa
  const CONDICION = /depend|seg[uú]n|sujet|\bsi (?:confirm|nos|la|el|tu|hay)|\bif\b|subject to|cotizaci|presupuesto|\bquote|\bestimate|confirm(?:a|ar[aá]|en|amos)\b|disponib|availab|puedes|you can/i;
"""
def api(wid, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
def cambiar(s, a, b): assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)
ruta = lambda f, x: os.path.join(RES, f'{f}-{x}-fecha-2026-12-17.json')
if sys.argv[1] == 'preparar':
    vieja = open(SRC, encoding='utf-8').read().replace('\r\n', '\n').strip(); assert 'ítem 855' not in vieja
    nueva = cambiar(vieja, "  };\n  // Sobre qué es la promesa.", TIPO + "  };\n" + EXC + "  // Sobre qué es la promesa.")
    nueva = cambiar(nueva, "!(pregunta && t !== 'algo gratis') &&", "!(pregunta && t !== 'algo gratis') && !(t === 'una fecha' && CONDICION.test(f)) &&")
for f, (wid, nodo) in F.items():
    if sys.argv[1] == 'preparar':
        w = api(wid); json.dump(w, open(ruta(f, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False)
        n = next(n for n in w['nodes'] if n['name'] == nodo); c = cambiar(n['parameters']['jsCode'], vieja, nueva); n['parameters']['jsCode'] = c
        json.dump(w, open(ruta(f, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False)
        p = ruta(f, 'nodo') + '.js'; open(p, 'w', encoding='utf-8').write('async function x(){' + c + '\n}'); subprocess.run(['node', '--check', p], check=True); os.remove(p)
        print('preparado', f, w['active'])
    else:
        a, d = (json.load(open(ruta(f, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(wid); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(wid)
        print(f, 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones:', v['connections'] == a['connections'], 'ajustes:', v['settings'] == a['settings'], 'vivo=probado:', v['nodes'] == d['nodes'])
if sys.argv[1] == 'preparar': open(SRC, 'w', encoding='utf-8', newline='').write(nueva + '\n')
