"""Pone en n8n la versión actual (del disco) de una función de control, en lugar de la última subida a git.
Uso: python reemplazar_traba.py preparar|aplicar <etiqueta>   (BASE=vivo: si lo vivo aún no está en git)   (respalda en respaldos-locales/; preparar no toca n8n)"""
import json, sys, os, subprocess, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
F = {'community-ai': ('62tIvF0snsrMj0sM', '🔍 Parsear Respuesta Community AI', 'traba_promesas_g54.js'), 'sales-ai': ('otycsrxrMEMuxuwD', '🔍 Parsear Respuesta IA', 'traba_promesas_g54.js'), 'marco-03': ('J8qbKOF7t4GnhRDT', '🔍 Parsear Respuesta IA', 'traba_compromisos_marco.js')}
def api(wid, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
lim = lambda t: t.replace('\r\n', '\n').strip()
ruta = lambda f, x: os.path.join(RES, f'{f}-{x}-{sys.argv[2]}.json')
for f, (wid, nodo, src) in F.items():
    if sys.argv[1] == 'preparar':
        vieja = lim(subprocess.run(['git', 'show', 'HEAD:./' + src], cwd=AQUI, capture_output=True, check=True).stdout.decode('utf-8')); nueva = lim(open(os.path.join(AQUI, src), encoding='utf-8').read())
        w = api(wid); json.dump(w, open(ruta(f, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False)
        n = next(n for n in w['nodes'] if n['name'] == nodo); c = n['parameters']['jsCode']
        if os.environ.get('BASE') == 'vivo':  # la función viva aún no está en git: se toma de n8n, de la primera línea a las dos últimas
            a = c.index(nueva.splitlines()[0]); fin = '\n'.join(nueva.splitlines()[-2:]); vieja = c[a:c.index(fin, a) + len(fin)]
        assert c.count(vieja) == 1, (f, 'la función viva no es la de git')
        c = c.replace(vieja, nueva); n['parameters']['jsCode'] = c; json.dump(w, open(ruta(f, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False)
        p = ruta(f, 'nodo') + '.js'; open(p, 'w', encoding='utf-8').write('async function x(){' + c + '\n}'); subprocess.run(['node', '--check', p], check=True); os.remove(p)
        print('preparado', f, w['active'])
    else:
        a, d = (json.load(open(ruta(f, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(wid); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(wid)
        print(f, 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones:', v['connections'] == a['connections'], 'ajustes:', v['settings'] == a['settings'], 'vivo=probado:', v['nodes'] == d['nodes'])
