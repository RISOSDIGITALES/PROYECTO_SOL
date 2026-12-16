"""Ítem 837 (16-dic): Community AI contesta en el idioma del comentario (para todas las empresas).
Uso: python parche_idioma_community.py preparar | aplicar  (preparar respalda en respaldos-locales/ y no toca n8n)
"""
import json, sys, os, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
WID, NODO = '62tIvF0snsrMj0sM', '🔧 Preparar Contexto Community AI'
def api(m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + WID, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
antes, desp = (os.path.join(RES, f'community-ai-{x}-idioma-2026-12-16.json') for x in ('antes', 'despues'))
def cod(w): return next(n for n in w['nodes'] if n['name'] == NODO)['parameters']
IDIOMA = r"""// 16-dic (ítem 837): idioma de la respuesta = idioma del comentario. Sin IA, contando palabras típicas (como Sales AI).
const idiomaDe = (t) => {
  const s = String(t || '').toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/https?:\/\/\S+|@\S+/g, ' ');
  const EN = s.match(/(?<![\p{L}])(i|i'm|the|you|need|have|want|please|thanks|thank|yes|for|and|my|is|are|can|would|like|to|of|with|this|that|hi|hello|good|great|love|nice|morning|how|much|what|when|where|price|quote|send|ship|shipping|we|our|your|will|do|does|it's|don't|could|about|looking|get|know|awesome|delivery)(?![\p{L}])/gu) || [];
  const ES = s.match(/(?<![\p{L}])(quiero|necesito|tengo|hola|gracias|por|sí|si|para|con|una|un|que|qué|me|mi|el|la|los|las|de|en|es|son|buenas|buenos|cuánto|cuanto|cómo|como|precio|precios|cotización|cotizar|soy|pero|cuando|donde|dónde|este|esta|también|muy|más|porque|hay|del|al|se|lo|ya|favor|empresa|servicio|tienen|hacen|puedo|quisiera|información|info|excelente|bueno)(?![\p{L}])/gu) || [];
  return EN.length === ES.length ? '' : (EN.length > ES.length ? 'inglés' : 'español');
};
const idioma = idiomaDe(evento.mensaje);
const reglaIdioma = idioma
  ? `IDIOMA: el usuario escribió en ${idioma}. La RESPUESTA y la PREGUNTA van en ${idioma}, aunque estas instrucciones estén en otro idioma. Las etiquetas (INTENCIÓN, RESPUESTA, LEAD…) y el valor de LEAD no se traducen.`
  : 'IDIOMA: la RESPUESTA y la PREGUNTA van en el mismo idioma en que escribió el usuario; si no se puede saber, en el del post comentado y, si tampoco, en español. Las etiquetas (INTENCIÓN, RESPUESTA, LEAD…) y el valor de LEAD no se traducen.';
"""
if sys.argv[1] == 'preparar':
    w = api(); json.dump(w, open(antes, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    p = cod(w); c = p['jsCode'].replace('\r\n', '\n'); assert 'reglaIdioma' not in c
    for a, b in (("const mensajeUsuario = `Plataforma:", IDIOMA + "const mensajeUsuario = `Plataforma:"), ("Mensaje del usuario: ${evento.mensaje}`;", "Mensaje del usuario: ${evento.mensaje}\n\n${reglaIdioma}`;")):
        assert c.count(a) == 1, a; c = c.replace(a, b)
    p['jsCode'] = c; json.dump(w, open(desp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('preparado', w['active'])
else:
    a, d = json.load(open(antes, encoding='utf-8')), json.load(open(desp, encoding='utf-8')); v = api(); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
    ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
    api('PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api()
    print('aplicado activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones iguales:', v['connections'] == a['connections'], 'settings iguales:', v['settings'] == a['settings'], 'vivo = probado:', cod(v)['jsCode'] == cod(d)['jsCode'])
