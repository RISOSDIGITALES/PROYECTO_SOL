"""Ideas AI: el paso de tendencias sirve para cualquier rubro, no solo carga (17-dic, ítem 851).
Uso: python parche_tendencias_ideas.py probar | aplicar
'probar' corre los nodos nuevos en un flujo temporal (NewsAPI y Groq reales, sin guardar nada) y lo borra."""
import json, os, sys, time, urllib.request, urllib.error
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = dict(l.split('=', 1) for l in open(R + '/.secrets.local.md', encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
N8N = 'https://n8n.mdarthurdigital.com'
IDW = 'nHawWPIIu51ABBgl'


def q(m, p, b=None, base=N8N + '/api/v1'):
    r = urllib.request.Request(base + p, method=m, data=json.dumps(b).encode() if b is not None else None,
                               headers={'X-N8N-API-KEY': SEC['N8N_API_TOKEN'].strip(), 'User-Agent': 'diag', 'Content-Type': 'application/json'})
    return json.loads(urllib.request.urlopen(r, timeout=300).read() or b'{}')


def nodo(w, n):
    return next(x for x in w['nodes'] if x['name'] == n)


def cambiar(s, a, b):
    assert s.count(a) == 1, (a[:70], s.count(a))
    return s.replace(a, b)


MAPA = r"""
// 17-dic: rubros en español o inglés, sin acentos. Antes casi todos eran de carga y el resto
// buscaba su rubro en español en noticias en inglés: no encontraba nada.
if (!Object.keys(industryMap).some(k => industry.includes(k))) {
  const r = industry.normalize('NFD').replace(/[̀-ͯ]/g, '');
  const RUBROS = [
    [/hotel|hosped|hosteler|turis|touris|travel|viaje/, '"hotel industry" OR "travel demand" OR "tourism" OR "travelers" OR "hotel rates"'],
    [/restaur|gastronom|comida|aliment|cafeter|panader|catering/, '"restaurant industry" OR "dining trends" OR "food prices" OR "food safety"'],
    [/dental|odonto|dentist/, '"dental care" OR "oral health" OR "dental insurance"'],
    [/salud|clinic|medic|health|hospital|farmac/, '"health care costs" OR "preventive care" OR "patients" OR "health insurance"'],
    [/veterin|mascota|\bpets?\b/, '"pet care" OR "pet owners" OR "veterinary"'],
    [/bellez|estetic|spa\b|salon|peluquer|barber|beauty|cosmet/, '"beauty industry" OR "skin care" OR "hair care" OR "beauty trends"'],
    [/gimnas|fitness|deport|\bgym/, '"fitness trends" OR "gym members" OR "workout"'],
    [/inmobil|bienes raices|real estate|propiedad/, '"housing market" OR "mortgage rates" OR "home buyers" OR "real estate market"'],
    [/legal|abogad|law|jurid|inmigra/, '"law firms" OR "new law" OR "court ruling" OR "immigration rules"'],
    [/contab|contad|account|impuest|financ|segur[oa]s|insur/, '"small business taxes" OR "tax season" OR "insurance rates" OR "personal finance"'],
    [/educa|escuela|colegio|academ|school|capacita/, '"education" OR "students" OR "online learning"'],
    [/constru|remodel|techo|roof|plomer|electric|carpinter/, '"home improvement" OR "building materials" OR "construction costs" OR "contractors"'],
    [/limpie|clean/, '"cleaning services" OR "cleaning industry"'],
    [/auto|taller|mecanic|vehic|\bcar\b/, '"car repair" OR "auto industry" OR "car prices" OR "car owners"'],
    [/ropa|moda|fashion|boutique/, '"fashion industry" OR "apparel" OR "shopping trends"'],
    [/retail|tienda|comercio|store/, '"retail sales" OR "shoppers" OR "consumer spending"'],
    [/market|publicid|agencia|software|informat|digital/, '"digital marketing" OR "small business technology" OR "artificial intelligence" AND "small business"'],
    [/evento|boda|fiesta|event|wedding/, '"event industry" OR "weddings" OR "event planning"'],
  ];
  const hit = RUBROS.find(([re]) => re.test(r));
  if (hit) query = hit[1];
}

return [{ json: { newsapi_query: query } }];"""


# La IA promete plazos aunque se le prohíba (visto en 2 de 2 pruebas): se quita la oración.
CONTROL = r"""
// 17-dic: oraciones que prometen plazos, garantías o llegada a tiempo no pasan a la idea.
const DURA = /mism[oa] d[ií]a|same[- ]day|garant[ií]|guarantee|\bgratis\b|for free/i;
const PROMESA = /en (menos de )?\\d+ ?(h|hs|horas|d[ií]as)\\b|\\b24\\/7\\b|(lleg|arriv|entreg|deliver)\\S* [^.?!]{0,40}(a tiempo|on time|intact|sin (da[ñn]os|problemas|retras)|safely)|sin riesgo|risk[- ]free|100 ?%|\\bgratis\\b|for free/i;
const sinPromesas = t => (String(t || '').match(/[^.?!]+[.?!]*/g) || []).filter(o => !DURA.test(o) && (/\?\s*$/.test(o) || !PROMESA.test(o))).join('').trim();
tema.trend_topic = sinPromesas(tema.trend_topic);
tema.trend_justify = sinPromesas(tema.trend_justify);
""".replace('\\\\', '\\')


def parchar(w):
    x = nodo(w, '✅ Evaluar Verificación Tendencia')['parameters']
    x['jsCode'] = cambiar(x['jsCode'], '\nconst titularOk = ', CONTROL + 'const titularOk = ')
    x = nodo(w, '🔧 Preparar Query NewsAPI')['parameters']
    x['jsCode'] = cambiar(x['jsCode'], '\nreturn [{ json: { newsapi_query: query } }];', MAPA)
    x = nodo(w, '🧠 Groq: Analizar Tendencias')['parameters']
    s = x['jsonBody']
    E = "$('🏢 Obtener Empresa G54').item.json.data"
    NL = '\\n' if ') + \\"\\nCiudad' in s or '\\nCiudad: ' in s else '\n'
    s = cambiar(s, NL + 'Ciudad: ', NL + 'Qué hace: " + String(' + E + ".description || '').replace(/[*#]/g, '').replace(/\\s+/g, ' ').slice(0, 700) + \"" + NL + 'Ciudad: ')
    s = cambiar(s, 'en la zona que atiende o en los envíos que hace (normas de exportación, aduanas, fletes, puertos, aranceles, su rubro)',
                'en la zona que atiende o en lo que esta empresa hace según \\"Qué hace\\" (normas, costos, temporadas o cambios de SU rubro)')
    s = cambiar(s, 'que solo se relaciona porque \\"todo se envía en algún cajón\\" NO sirve', 'que solo se relaciona de forma general NO sirve')
    s = cambiar(s, 'Preguntate:', 'Pregúntate:')
    s = cambiar(s, 'Responde SOLO en JSON válido sin markdown:', 'PROHIBIDO atribuirle a la empresa algo que no esté en \\"Qué hace\\": ni servicios, ni planes, ni precios accesibles, ni certificaciones, ni tecnología. Nunca prometas plazos de entrega, garantías ni resultados, aunque aparezcan ahí. Si la única forma de unir el titular con la empresa es inventarle algo, ese titular no sirve.' + NL + NL + 'Responde SOLO en JSON válido sin markdown:')
    s = cambiar(s, 'explicá por qué', 'explica por qué')
    s = cambiar(s, '\\"Crecimiento del comercio entre EE.UU. e India impulsa la demanda de embalaje industrial en el sur de Florida\\"',
                '\\"Crecimiento de [sector] impulsa la demanda de [servicio de la empresa] en [zona]\\"')
    s = cambiar(s, '\\"¿Tu carga hacia India está creciendo más rápido que tu logística? Así evitás que un embalaje improvisado te cueste el envío\\"',
                '\\"¿[situación concreta que vive ese lector por la noticia]? Así evitas [el problema que le preocupa]\\" (los corchetes son solo la forma: complétalos con lo de ESTA empresa y nunca los copies)')
    x['jsonBody'] = s
    return w


def probar(w):
    vivo = json.loads(urllib.request.urlopen(urllib.request.Request('https://apigrowth.mdarthurdigital.com/api/n8n/companies/1', headers={'User-Agent': 'diag'}), timeout=30).read())['data']
    hotel = json.loads(urllib.request.urlopen(urllib.request.Request('https://apigrowth.mdarthurdigital.com/api/n8n/companies/6', headers={'User-Agent': 'diag'}), timeout=30).read())['data']
    dental = {'name': 'Clínica Dental Prueba', 'industry': 'Odontología', 'base_city': 'Orlando', 'geography': 'Orlando, Florida', 'description': 'Clínica dental familiar: limpiezas, ortodoncia e implantes. Acepta seguros dentales.'}
    news = next(x for x in w['nodes'] if x['type'].endswith('httpRequest') and 'newsapi' in json.dumps(x['parameters']).lower() and 'erificar' not in x['name'])
    cadena = ['🏢 Obtener Empresa G54', '🎯 Obtener Estrategia G54', '🔧 Preparar Query NewsAPI', news['name'], '📋 Extraer Titulares News', '🧠 Groq: Analizar Tendencias', '🔍 Parsear Tema Tendencia']
    path = 'temp-tendencias-%d' % time.time()
    ns = [{'name': 'W', 'type': 'n8n-nodes-base.webhook', 'typeVersion': 2, 'position': [0, 0], 'parameters': {'path': path, 'httpMethod': 'POST', 'responseMode': 'lastNode'}, 'webhookId': path}]
    for i, c in enumerate(cadena):
        o = json.loads(json.dumps(nodo(w, c))); o['position'] = [200 * (i + 1), 0]; o.pop('id', None)
        if i == 0: o = {'name': c, 'type': 'n8n-nodes-base.code', 'typeVersion': 2, 'position': o['position'], 'parameters': {'jsCode': "return [{json:{data:$('W').first().json.body}}];"}}
        if i == 1: o = {'name': c, 'type': 'n8n-nodes-base.code', 'typeVersion': 2, 'position': o['position'], 'parameters': {'jsCode': 'return [{json:{data:{}}}];'}}
        if c == '📋 Extraer Titulares News': o['typeVersion'] = nodo(w, c)['typeVersion']
        ns.append(o)
    ns.append({'name': 'Fin', 'type': 'n8n-nodes-base.code', 'typeVersion': 2, 'position': [1800, 0], 'parameters': {'jsCode': "return [{json:{q:$('🔧 Preparar Query NewsAPI').first().json.newsapi_query, tit:$('📋 Extraer Titulares News').first().json.headlines, r:$input.first().json, uso:($('🧠 Groq: Analizar Tendencias').first().json.usage||{}).total_tokens, err:$('🧠 Groq: Analizar Tendencias').first().json.error}}];"}})
    names = [x['name'] for x in ns]
    t = q('POST', '/workflows', {'name': 'TEMP tendencias', 'nodes': ns, 'connections': {a: {'main': [[{'node': b, 'type': 'main', 'index': 0}]]} for a, b in zip(names, names[1:])}, 'settings': {'executionOrder': 'v1'}})
    try:
        q('POST', f"/workflows/{t['id']}/activate", {}); time.sleep(3)
        for e in (vivo, hotel, dental):
            try: d = q('POST', '/' + path, e, N8N + '/webhook')
            except urllib.error.HTTPError as x: print('ERROR', x.code, x.read()[:300]); continue
            print('\n##', e['name'], '|', e['industry']); print(json.dumps(d, ensure_ascii=False, indent=1)[:2300]); time.sleep(20)
    finally:
        q('POST', f"/workflows/{t['id']}/deactivate", {})
        for _ in range(6):
            time.sleep(5)
            try: q('DELETE', f"/workflows/{t['id']}"); print('temporal borrado'); break
            except urllib.error.HTTPError as x: print('reintento', x.code)


if __name__ == '__main__':
    w = q('GET', '/workflows/' + IDW); antes = json.loads(json.dumps(w)); parchar(w)
    if sys.argv[1:] == ['aplicar']:
        json.dump(antes, open(R + '/PROYECTO-SOL/respaldos-locales/ideas-ai-antes-tendencias-2026-12-17.json', 'w', encoding='utf-8'), ensure_ascii=False)
        assert q('GET', '/workflows/' + IDW)['versionId'] == antes['versionId']
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataErrorExecution', 'saveDataSuccessExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        q('PUT', '/workflows/' + IDW, {'name': w['name'], 'nodes': w['nodes'], 'connections': w['connections'], 'settings': {k: v for k, v in w['settings'].items() if k in ok}})
        z = q('GET', '/workflows/' + IDW); v = {x['name']: x for x in antes['nodes']}
        print('activo', z['active'], 'cambiaron', [x['name'] for x in z['nodes'] if x['parameters'] != v[x['name']]['parameters']], 'ajustes iguales', z['settings'] == antes['settings'])
    else: probar(w)
