"""Ítem 835 (16-dic): control de promesas en Community AI y Sales AI, y lector de Community que entiende JSON.

Uso: python parche_traba_promesas_g54.py preparar | aplicar
preparar: baja los dos flujos vivos, los respalda en respaldos-locales/ y deja los parchados al lado (no toca n8n).
aplicar: sube los parchados, solo si el flujo vivo no cambió desde «preparar».
"""
import json, sys, os, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
N = 'https://n8n.mdarthurdigital.com/api/v1/workflows/'
FUNCION = open(os.path.join(AQUI, 'traba_promesas_g54.js'), encoding='utf-8').read().strip()
MARCA = '// 16-dic (ítem 835): control de promesas'

def api(wid, m='GET', b=None):
    r = urllib.request.Request(N + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())

def reemplazar(c, viejo, nuevo):
    if c.count(viejo) != 1: raise SystemExit('no encontré exactamente una vez: ' + viejo[:70])
    return c.replace(viejo, nuevo, 1)

def community(c):
    c = reemplazar(c, "const get = (label) => {\n", """// 16-dic (ítem 835): si el prompt del bot pide JSON, la IA a veces contesta en JSON; antes no se entendía,
// salía la respuesta fija y, con la temperatura vacía, cualquiera contaba como interesado.
const sinTildes = s => String(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toUpperCase().replace(/_/g, ' ').trim();
let enJson = null;
try {
  const m = texto.match(/\\{[\\s\\S]*\\}/);
  const o = m ? JSON.parse(m[0]) : null;
  if (o && typeof o === 'object') {
    enJson = {};
    for (const [k, v] of Object.entries(o)) if (typeof v === 'string') enJson[sinTildes(k)] = v.replace(/\\s*\\n+\\s*/g, ' ').trim();
    enJson.RESPUESTA = enJson.RESPUESTA || enJson.MENSAJE || '';
    enJson.LEAD = enJson.LEAD || enJson.CLASIFICACION || '';
  }
} catch (e) { enJson = null; }
const get = (label) => {
  const j = enJson ? enJson[sinTildes(label.replace('[OÓ]', 'O'))] : '';
  if (j) return j; // si no está en el JSON, se busca en el texto como siempre
""")
    c = reemplazar(c, "const lead = get('LEAD');", "const leadCrudo = sinTildes(get('LEAD')).toLowerCase();\nconst lead = /caliente/.test(leadCrudo) ? 'caliente' : /tibio/.test(leadCrudo) ? 'tibio' : 'frío'; // vacío o raro = frío (16-dic)")
    c = reemplazar(c, "const filtro = filtrarRespuesta(trabaPrecios.msg, {", FUNCION + """
let textoPost = '';
try { const pr = $('📄 Obtener Contenido del Post').item.json || {}; textoPost = pr.message || ''; } catch (e) {}
const trabaPromesas = quitarPromesasNoAutorizadas(trabaPrecios.msg, [ctxFiltro.promptSistema || '', systemPromptBot, (() => { const e = perfilRaw.data || perfilRaw || {}; return [e.description, e.value_proposition, e.products_services].filter(x => typeof x === 'string').join('\\n'); })(), textoPost].join('\\n'));

const filtro = filtrarRespuesta(trabaPromesas.msg, {""")
    return reemplazar(c, "  precios_quitados: trabaPrecios.quitados\n", "  precios_quitados: trabaPrecios.quitados,\n  promesas_quitadas: trabaPromesas.quitadas\n")

def sales(c):
    a = "if (trabaPrecios.cambiado) result.mensaje = trabaPrecios.msg;\n"
    c = reemplazar(c, a, a + FUNCION + "\nconst trabaPromesas = quitarPromesasNoAutorizadas(result.mensaje || '', [ctx.promptSistema || '', catTxt, ctx.empresa_descripcion || '', ctx.bienvenida || '', ctx.followup24 || '', ctx.followup72 || ''].join('\\n'));\nif (trabaPromesas.cambiado) result.mensaje = trabaPromesas.msg;\n")
    return reemplazar(c, "  preciosQuitados: trabaPrecios.quitados\n", "  preciosQuitados: trabaPrecios.quitados,\n  promesasQuitadas: trabaPromesas.quitadas\n")

F = {'community-ai': ('62tIvF0snsrMj0sM', '🔍 Parsear Respuesta Community AI', community), 'sales-ai': ('otycsrxrMEMuxuwD', '🔍 Parsear Respuesta IA', sales)}
for k, (wid, nodo, fn) in F.items():
    antes, desp = (os.path.join(RES, f'{k}-{x}-promesas-2026-12-16.json') for x in ('antes', 'despues'))
    vivo = api(wid)
    if sys.argv[1] == 'preparar':
        json.dump(vivo, open(antes, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        n = [x for x in vivo['nodes'] if x['name'] == nodo]; assert len(n) == 1
        c = n[0]['parameters']['jsCode'].replace('\r\n', '\n'); assert MARCA not in c, 'ya parchado'
        n[0]['parameters']['jsCode'] = fn(c)
        json.dump(vivo, open(desp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('preparado', k, vivo['active'], len(vivo['nodes']))
    else:
        a, d = json.load(open(antes, encoding='utf-8')), json.load(open(desp, encoding='utf-8'))
        assert vivo['versionId'] == a['versionId'], k + ' cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}})
        v = api(wid)
        dif = [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y]
        print('aplicado', k, 'activo:', v['active'], 'nodos:', len(v['nodes']), 'cambiaron:', dif, 'conexiones iguales:', v['connections'] == a['connections'], 'settings iguales:', v['settings'] == a['settings'])
