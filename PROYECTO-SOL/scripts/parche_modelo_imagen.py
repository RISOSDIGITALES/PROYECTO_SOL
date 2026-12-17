"""Ítem 848 (17-dic): el generador de imágenes pasa de gpt-image-1.5 (apagado por OpenAI el 1-dic) a gpt-image-2.6-flare.
Uso: python parche_modelo_imagen.py probar CARPETA | aplicar   (probar = 2 llamadas PAGAS a OpenAI: pedir el sí antes)
"""
import json, sys, os, time, uuid, base64, urllib.request, urllib.error
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); WID = '1rsqmFabW5PjnlHy'; VIEJO, NUEVO = 'gpt-image-1.5', 'gpt-image-2.6-flare'; NODO = '🎨 OpenAI: Generar Imagen'
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
N = 'https://n8n.mdarthurdigital.com'
def req(u, m='GET', b=None):
    r = urllib.request.Request(u, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=200).read() or b'{}')
api = lambda p, m='GET', b=None: req(N + '/api/v1/workflows' + p, m, b)
w = api('/' + WID); n = next(x for x in w['nodes'] if x['name'] == NODO); assert n['parameters']['jsonBody'].count("'" + VIEJO + "'") == 1
if sys.argv[1] == 'probar':
    t = json.loads(json.dumps(n)); t['onError'] = 'continueRegularOutput'
    t['parameters']['jsonBody'] = n['parameters']['jsonBody'].replace("'" + VIEJO + "'", '$json.body.model').replace('$json.prompt', '$json.body.prompt').replace('$json.openaiSize', '$json.body.size')
    path = uuid.uuid4().hex
    f = api('', 'POST', {'name': 'TEMP imagen', 'settings': {'executionOrder': 'v1', 'saveDataSuccessExecution': 'none'}, 'connections': {'W': {'main': [[{'node': NODO, 'type': 'main', 'index': 0}]]}}, 'nodes': [{'id': 'w', 'name': 'W', 'type': 'n8n-nodes-base.webhook', 'typeVersion': 2, 'position': [0, 0], 'webhookId': str(uuid.uuid4()), 'parameters': {'httpMethod': 'POST', 'path': path, 'responseMode': 'lastNode', 'options': {}}}, t]})
    try:
        api(f"/{f['id']}/activate", 'POST'); time.sleep(6)
        for m in (VIEJO, NUEVO):
            t0 = time.time()
            try: r = req(f'{N}/webhook/{path}', 'POST', {'model': m, 'size': '1536x1024', 'prompt': 'A sturdy custom wooden shipping crate with its lid leaning beside it, in a clean bright workshop, horizontal social media photo, professional photography, natural light, no text, no logos, no watermark'})
            except urllib.error.HTTPError as e: r = {'error': f'HTTP {e.code} ' + e.read().decode()[:300]}
            r = r[0] if isinstance(r, list) else r; b = ((r.get('data') or [{}])[0] or {}).get('b64_json'); print(m, round(time.time() - t0), 's |', 'IMAGEN' if b else json.dumps(r.get('error', r), ensure_ascii=False)[:600], '| uso', r.get('usage'), flush=True)
            if b: open(os.path.join(sys.argv[2], m + '.jpg'), 'wb').write(base64.b64decode(b))
    finally:
        api(f"/{f['id']}/deactivate", 'POST')
        for _ in range(8):
            time.sleep(5)
            try: api(f"/{f['id']}", 'DELETE'); print('temporal borrado'); break
            except urllib.error.HTTPError as e: print('reintento', e.code)
if sys.argv[1] == 'aplicar':
    json.dump(w, open(os.path.join(AQUI, '..', 'respaldos-locales', 'generador-imagenes-antes-2026-12-17.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n['parameters']['jsonBody'] = n['parameters']['jsonBody'].replace(VIEJO, NUEVO)
    api('/' + WID, 'PUT', {'name': w['name'], 'nodes': w['nodes'], 'connections': w['connections'], 'settings': {x: y for x, y in w['settings'].items() if x in ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')}}); v = api('/' + WID)
    print('activo', v['active'], 'igual a lo enviado', v['nodes'] == w['nodes'] and v['connections'] == w['connections'], 'settings', v['settings'] == w['settings'], NUEVO in json.dumps(v['nodes']))
