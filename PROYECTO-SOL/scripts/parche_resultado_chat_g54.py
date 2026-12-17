"""Ítem 846 (17-dic): Sales AI y Community AI dejan de afirmar cómo o cuándo llega algo («tu carga llegará segura y a tiempo»).
Cambia la función de promesas viva por la de traba_promesas_g54.js. Uso: python parche_resultado_chat_g54.py preparar | aplicar
"""
import json, sys, os, subprocess, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
F = {'community-ai': ('62tIvF0snsrMj0sM', '🔍 Parsear Respuesta Community AI'), 'sales-ai': ('otycsrxrMEMuxuwD', '🔍 Parsear Respuesta IA')}
FUNCION = open(os.path.join(AQUI, 'traba_promesas_g54.js'), encoding='utf-8').read().strip()
ANCLA = "  };\n  // Sobre qué es la promesa."; AGREGADO = FUNCION[FUNCION.index('    // 17-dic (ítem 846)'):FUNCION.index(ANCLA)]
def api(wid, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
ruta = lambda f, x: os.path.join(RES, f'{f}-{x}-resultado-2026-12-17.json')
for f, (wid, nodo) in F.items():
    if sys.argv[1] == 'preparar':
        w = api(wid); json.dump(w, open(ruta(f, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        n = next(n for n in w['nodes'] if n['name'] == nodo); c = n['parameters']['jsCode']
        assert c.count(ANCLA) == 1 and 'ítem 846' not in c; c = c.replace(ANCLA, AGREGADO + ANCLA); n['parameters']['jsCode'] = c
        assert FUNCION in c, 'la función viva no es igual a la del repo'
        json.dump(w, open(ruta(f, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        p = ruta(f, 'nodo') + '.js'; open(p, 'w', encoding='utf-8').write('async function x(){' + c + '\n}'); subprocess.run(['node', '--check', p], check=True); os.remove(p)
        print('preparado', f, 'activo', w['active'], 'sintaxis bien')
    else:
        a, d = (json.load(open(ruta(f, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(wid); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(wid)
        print(f, 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones iguales:', v['connections'] == a['connections'], 'settings iguales:', v['settings'] == a['settings'], 'vivo = probado:', v['nodes'] == d['nodes'])
