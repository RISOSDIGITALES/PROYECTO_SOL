"""Preguntas frecuentes de Marco: desde G54, sin Airtable (7-dic-2026).

1) Las respuestas revisadas de la base vieja de Airtable (kb_cambios_2026-12-07.py, solo las activas) se
   suman a las preguntas frecuentes que CE ya tiene en G54 (config de WhatsApp, campo «faqs»).
2) En «Marco CE — 02 Contexto y Lead» (s1Z7jKoFzy5x7XvC) se saca el nodo «📚 Buscar KB» (Airtable, roto:
   nunca leyó nada) y «🔧 Combinar Datos» arma el contexto con esas preguntas de G54: solo si el mensaje
   es una pregunta y solo las 4 que más se parecen (en inglés van todas). Antes el campo «faqs» de G54 se
   leía pero no llegaba nunca al prompt.

Uso:  python -X utf8 faqs-g54-marco.py ver-faqs | simular-faqs | hacer-faqs
      python -X utf8 faqs-g54-marco.py copia | probar | probar-ia | hacer | probar-vivo
"""
import copy, json, os, secrets, sys, time, urllib.error, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
S = dict(l.strip().split('=', 1) for l in open(R + '/.secrets.local.md', encoding='utf-8') if '=' in l and not l.startswith('#'))
N = 'https://n8n.mdarthurdigital.com'
G = 'https://apigrowth.mdarthurdigital.com'
WID = 's1Z7jKoFzy5x7XvC'
RESPALDO = os.path.join(R, 'respaldos-kb-marco')

# Ya están en las preguntas que CE cargó en G54: no se repiten
YA_EN_G54 = {'rec4xFmeyzGqmLArk', 'recIcg71niy4qpi3B', 'recOkFDVCpR48ElfN'}


# ---------------------------------------------------------------- G54
def g54(m, p, body=None, tok=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json'}
    if tok:
        h['Authorization'] = 'Bearer ' + tok
    r = urllib.request.Request(G + p, method=m, data=json.dumps(body).encode() if body is not None else None, headers=h)
    return json.load(urllib.request.urlopen(r, timeout=60))


def con_sesion(fn):
    t = g54('POST', '/api/auth/login', {'email': 'master@growth54.local', 'password': S['G54_MASTER_PASSWORD']})['access_token']
    try:
        g54('POST', '/api/auth/switch-company', {'company_id': 1}, t)
        return fn(t)
    finally:
        g54('POST', '/api/auth/logout', {}, t)


def faqs_nuevas(actual):
    g = {}
    exec(open(os.path.join(AQUI, 'kb_cambios_2026-12-07.py'), encoding='utf-8').read(), g)
    viejo = json.load(open(os.path.join(AQUI, 'kb_antes_2026-12-07.json'), encoding='utf-8'))
    preg = {r['id']: next(v for k, v in r['fields'].items() if 'Pregunta' in k).strip() for r in viejo['records']}
    larga = {r['id']: r['fields'].get('respuesta_larga', '') for r in viejo['records']}
    bloques = []
    for rid, c in g['CAMBIOS'].items():
        if c.get('activo') != 'SI' or rid in YA_EN_G54:
            continue
        resp = (c.get('respuesta_larga') or larga[rid]).strip()
        bloques.append(f'P: {preg[rid]}\nR: {resp}')
    return actual.rstrip() + '\n\n' + '\n\n'.join(bloques)


def faqs(modo):
    def trabajo(t):
        d = g54('GET', '/api/whatsapp/config', tok=t)['data']
        actual = d.get('faqs') or ''
        if modo == 'ver-faqs':
            print(actual)
            return
        os.makedirs(RESPALDO, exist_ok=True)
        json.dump(d, open(os.path.join(RESPALDO, 'g54_whatsapp_config_antes_%s.json' % time.strftime('%Y%m%d_%H%M')), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        nuevo = faqs_nuevas(actual)
        print(nuevo)
        print('\n--- preguntas:', actual.count('P:'), '->', nuevo.count('P:'), '| caracteres:', len(actual), '->', len(nuevo))
        if modo != 'hacer-faqs':
            return
        if actual.count('P:') != 5:
            print('ALTO: las preguntas de G54 ya no son las 5 de antes; revisar a mano')
            return
        g54('PUT', '/api/whatsapp/config', {'faqs': nuevo}, t)
        d2 = g54('GET', '/api/whatsapp/config', tok=t)['data']
        otros = [k for k in d if k not in ('faqs', 'updated_at') and d[k] != d2.get(k)]
        print('guardado:', d2.get('faqs') == nuevo, '| otros campos cambiados:', otros or 'ninguno')
    con_sesion(trabajo)


# ---------------------------------------------------------------- n8n
def api(method, path, data=None):
    r = urllib.request.Request(N + '/api/v1' + path, method=method, data=json.dumps(data).encode() if data is not None else None,
                               headers={'X-N8N-API-KEY': S['N8N_API_TOKEN'], 'Content-Type': 'application/json'})
    try:
        return json.load(urllib.request.urlopen(r, timeout=120))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{method} {path}: {e.code} {e.read()[:500]}')


VIEJO_INICIO = "const kbRaw = $('📚 Buscar KB').first().json;"
VIEJO_FIN = "scored.map(r => `• ${r.pregunta}\\n  → ${r.corta}`).join('\\n');\n  }\n}\n"
NUEVO = r"""// Preguntas frecuentes de la empresa: G54 → config de WhatsApp → «faqs» (llega en waConfig.WA_FAQs).
// 7-dic: reemplaza la base vieja de Airtable. Solo si el mensaje es una pregunta, y solo las 4 que más
// se parecen (así no se gasta cupo de Groq en cada mensaje). Si la pregunta es en inglés, van todas:
// están escritas en español y no se pueden comparar palabra por palabra.
const sinTildes = s => String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const faqs = String(waConfig.WA_FAQs || '').split(/\n\s*\n/).map(b => {
  const m = b.match(/P:\s*([\s\S]*?)\n\s*R:\s*([\s\S]*)/);
  return m ? { p: m[1].trim(), r: m[2].trim().replace(/\s+/g, ' ') } : null;
}).filter(Boolean);
const VACIAS = new Set(['para','tienen','tiene','hacen','hace','pueden','puede','puedo','como','cuanto','cuanta','cuantos','cuando','donde',
  'esta','este','estos','estas','quiero','necesito','tengo','hola','buenas','buenos','gracias','favor','ustedes','usted','tambien','pero',
  'porque','sobre','desde','hasta','cual','cuales','mucho','algun','alguna','nuestro','nuestra','nuestros','crating','express','cajon',
  'cajones','caja','cajas','madera','embalaje','embalajes','ellos','todos','todas','solo','sola','ofrecen','manejan','trabajan',
  'with','have','your','that','this','what','does','there','about','need','want','from','they']);
const palabras = s => sinTildes(s).split(/[^a-z0-9-]+/).filter(w => w.length >= 4 && !VACIAS.has(w)).map(w => w.slice(0, 5));
const textoMsg = sinTildes(inp.texto).trim();
const enIngles = /\b(do|does|can|could|how|what|where|when|which|is there|are you|you|your|the)\b/.test(textoMsg)
  && !/\b(que|como|donde|cuanto|tienen|hacen|pueden|ustedes|el|la|los|las)\b/.test(textoMsg);
const esPregunta = /[?¿]/.test(String(inp.texto || ''))
  || /^(que|como|cuando|donde|cuanto|cuanta|cuantos|cual|cuales|hacen|tienen|aceptan|pueden|puedo|ofrecen|cobran|hay|trabajan|venden|atienden|do|does|can|could|how|what|where|when|which|is|are)\b/.test(textoMsg);

let kbContexto = '';
if (esPregunta && faqs.length) {
  let elegidas = [];
  if (enIngles) {
    elegidas = faqs;
  } else {
    const msgP = new Set(palabras(inp.texto));
    const puntaje = faqs.map(f => {
      const fp = new Set(palabras(f.p)), fr = new Set(palabras(f.r));
      let s = 0;
      for (const w of msgP) s += fp.has(w) ? 2 : (fr.has(w) ? 1 : 0);
      return { ...f, s };
    }).filter(f => f.s >= 1).sort((a, b) => b.s - a.s);
    // Si alguna coincide en la pregunta, las 4 mejores; si solo coinciden en la respuesta, las 2 mejores.
    elegidas = puntaje.some(f => f.s >= 2) ? puntaje.filter(f => f.s >= 2).slice(0, 4) : puntaje.slice(0, 2);
  }
  if (elegidas.length) {
    kbContexto = '\n\nPREGUNTAS FRECUENTES DE LA EMPRESA (datos verificados: si el cliente pregunta por algo de esto, respóndele con estos datos, en su idioma y en una o dos oraciones; conserva las condiciones que traen (por ejemplo «según el volumen» o «un vendedor te lo confirma»), no agregues datos que no estén aquí y no saques precios de aquí):\n' +
      elegidas.map(f => `• ${f.p}\n  → ${f.r}`).join('\n');
  }
}
"""


def arreglar(wf):
    wf = copy.deepcopy(wf)
    wf['nodes'] = [n for n in wf['nodes'] if n['name'] != '📚 Buscar KB']
    con = wf['connections']
    con.pop('📚 Buscar KB', None)
    con['📋 Buscar Lead'] = {'main': [[{'node': '🔧 Combinar Datos', 'type': 'main', 'index': 0}]]}
    comb = [n for n in wf['nodes'] if n['name'] == '🔧 Combinar Datos'][0]
    js = comb['parameters']['jsCode']
    i = js.index(VIEJO_INICIO)
    j = js.index(VIEJO_FIN, i) + len(VIEJO_FIN)
    comb['parameters']['jsCode'] = js[:i] + NUEVO + js[j:]
    assert 'Buscar KB' not in json.dumps(wf['nodes'], ensure_ascii=False) + json.dumps(con, ensure_ascii=False)
    return wf


def cuerpo(wf, nombre=None):
    keep = ('executionOrder', 'saveManualExecutions', 'callerPolicy', 'errorWorkflow', 'timezone', 'saveDataErrorExecution',
            'saveDataSuccessExecution', 'saveExecutionProgress', 'executionTimeout')
    return {'name': nombre or wf['name'], 'nodes': wf['nodes'], 'connections': wf['connections'],
            'settings': {k: v for k, v in wf.get('settings', {}).items() if k in keep}}


PRUEBAS = [
    '¿Pueden entregar hoy mismo? Es urgente',
    'Hola, ¿dónde están ubicados?',
    'Necesito un cajón de 30x20x25 pulgadas',
    'mi correo es juan@ejemplo.com',
    '¿Hacen descuento si pido 5 cajas?',
    '¿Aceptan Zelle?',
    'Do you have ISPM-15 certification?',
    '¿Cobran por la entrega a Hialeah?',
    '¿Qué pasa si me equivoqué en las medidas?',
    'Buenos días',
    '¿Cuál es su horario?',
    '¿Aceptan devoluciones?',
    '¿Tienen pedido mínimo?',
]


def probar(con_ia, en_vivo=False):
    if en_vivo:
        cid = WID
    else:
        vivo = api('GET', f'/workflows/{WID}')
        cid = api('POST', '/workflows', cuerpo(arreglar(vivo), 'TEMP copia 02 preguntas G54 (borrar)'))['id']
    path = 'tmp-faq-prueba-' + secrets.token_hex(8)

    def llamar(wf_id, nombre, x):
        return {'id': nombre, 'name': nombre, 'type': 'n8n-nodes-base.executeWorkflow', 'typeVersion': 1.2, 'position': [x, 0],
                'parameters': {'source': 'database', 'workflowId': {'__rl': True, 'value': wf_id, 'mode': 'id'},
                               'workflowInputs': {'mappingMode': 'defineBelow', 'value': {}, 'matchingColumns': [], 'schema': [],
                                                  'attemptToConvertTypes': False, 'convertFieldsToString': True},
                               'options': {'waitForSubWorkflow': True}}}
    nodos = [
        {'id': 'w', 'name': 'Webhook', 'type': 'n8n-nodes-base.webhook', 'typeVersion': 2, 'position': [0, 0],
         'parameters': {'path': path, 'httpMethod': 'POST', 'responseMode': 'lastNode', 'responseData': 'firstEntryJson'}, 'webhookId': path},
        {'id': 'e', 'name': 'Entrada', 'type': 'n8n-nodes-base.code', 'typeVersion': 2, 'position': [150, 0],
         'parameters': {'jsCode': "const b=$json.body;return [{json:{telefono:b.telefono,texto:b.texto,nombreContacto:'Prueba FAQ',canal:'whatsapp'}}];"}},
        llamar(cid, 'Copia 02', 300),
    ]
    orden = ['Webhook', 'Entrada', 'Copia 02']
    if con_ia:
        nodos += [llamar('1PXcg3dOQBt8hrrT', '01 Clasificador', 450), llamar('J8qbKOF7t4GnhRDT', '03 Generador IA', 600)]
        orden += ['01 Clasificador', '03 Generador IA']
        salida = "const kb=$('Copia 02').first().json.kbContexto||'';return [{json:{kb, mensaje:$json.mensaje||$json.mensajeFinal||JSON.stringify($json).slice(0,400)}}];"
    else:
        salida = "return [{json:{kb:$json.kbContexto||''}}];"
    nodos.append({'id': 's', 'name': 'Salida', 'type': 'n8n-nodes-base.code', 'typeVersion': 2, 'position': [800, 0], 'parameters': {'jsCode': salida}})
    orden.append('Salida')
    con = {a: {'main': [[{'node': b, 'type': 'main', 'index': 0}]]} for a, b in zip(orden, orden[1:])}
    lid = api('POST', '/workflows', {'name': 'TEMP lanzador prueba preguntas Marco (borrar)', 'settings': {'executionOrder': 'v1'},
                                     'nodes': nodos, 'connections': con})['id']
    try:
        if not en_vivo:
            api('POST', f'/workflows/{cid}/activate')
        api('POST', f'/workflows/{lid}/activate')
        time.sleep(2)
        for k, t in enumerate(PRUEBAS[:3] if en_vivo else PRUEBAS):
            r = urllib.request.Request(N + '/webhook/' + path, method='POST', headers={'Content-Type': 'application/json'},
                                       data=json.dumps({'telefono': '+1000000%04d' % (k + 7100), 'texto': t}).encode())
            try:
                d = json.load(urllib.request.urlopen(r, timeout=180))
            except urllib.error.HTTPError as e:
                print(f'«{t}» -> ERROR {e.code} {e.read()[:300]}')
                continue
            preg = [x.split('\n')[0] for x in d.get('kb', '').split('• ')[1:]]
            print(f'«{t}» -> {len(preg)} preguntas: {preg}')
            if con_ia:
                print('   Marco:', d.get('mensaje'))
    finally:
        api('POST', f'/workflows/{lid}/deactivate')
        api('DELETE', f'/workflows/{lid}')
        if not en_vivo:
            try:
                api('POST', f'/workflows/{cid}/deactivate')
            except Exception:
                pass
            api('DELETE', f'/workflows/{cid}')
        print('flujos temporales borrados', lid, '' if en_vivo else cid)


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else 'ver-faqs'
    if modo.endswith('faqs'):
        faqs(modo)
    elif modo == 'copia':
        os.makedirs(RESPALDO, exist_ok=True)
        vivo = api('GET', f'/workflows/{WID}')
        dest = os.path.join(RESPALDO, f'02_antes_{time.strftime("%Y%m%d_%H%M")}.json')
        json.dump(vivo, open(dest, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('copia en', dest)
    elif modo in ('probar', 'probar-ia'):
        probar(modo == 'probar-ia')
    elif modo == 'probar-vivo':
        probar(False, en_vivo=True)
    elif modo == 'hacer':
        vivo = api('GET', f'/workflows/{WID}')
        nuevo = arreglar(vivo)
        api('PUT', f'/workflows/{WID}', cuerpo(nuevo))
        d = api('GET', f'/workflows/{WID}')
        a = {n['name']: n.get('parameters') for n in d['nodes']}
        b = {n['name']: n.get('parameters') for n in nuevo['nodes']}
        dif = [k for k in set(a) | set(b) if json.dumps(a.get(k), sort_keys=True) != json.dumps(b.get(k), sort_keys=True)]
        act = d.get('activeVersion') or {}
        print('subido | activo:', d.get('active'), '| nodos distintos a lo previsto:', dif or 'ninguno',
              '| conexiones como se previó:', d['connections'] == nuevo['connections'],
              '| versión activa con el arreglo:', 'Buscar KB' not in json.dumps(act.get('nodes', []), ensure_ascii=False) if act else 'sin dato')


main()
