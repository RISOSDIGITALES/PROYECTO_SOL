"""Ítem 854 (17-dic): Marco no asegura fechas ni cómo llega la carga. Cambia solo esa oración.
Uso: python parche_plazo_marco.py preparar | aplicar"""
import json, sys, os, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = AQUI + '/../respaldos-locales/'
sec = dict(l.split('=', 1) for l in open(AQUI + '/../../.secrets.local.md', encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
NODO, IDW = '🔍 Parsear Respuesta IA', 'J8qbKOF7t4GnhRDT'
ANTES, DESP = RES + 'marco-03-antes-plazo-2026-12-17.json', RES + 'marco-03-despues-plazo-2026-12-17.json'
def api(m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + IDW, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
def nodo(w): return next(n for n in w['nodes'] if n['name'] == NODO)
REGLA = r"""
  // 17-dic (ítem 854): asegurar una fecha o cómo llega la carga. Se cambia solo esa oración; con condición (según volumen, si confirmas…) pasa.
  const DIA = '(?:hoy|manana|lunes|martes|miercoles|jueves|viernes|sabado|domingo|mismo dia|fecha|today|tomorrow|monday|tuesday|wednesday|thursday|friday|saturday|sunday|same day|deadline|\\d{1,2})';
  const FECHA = new RegExp('\\b(?:podemos|tendremos|tendras|estara|estaran|entregamos|entregaremos|llegara|aseguramos|garantizamos|we can|we will|we\'ll|it will|it\'ll|will be|you\'ll)\\b[^.!?]{0,60}\\b(?:list[oa]s?|entreg\\w*|llegara|ready|deliver\\w*|done|arrive)\\b[^.!?]{0,30}\\b' + DIA + '\\b|\\b(?:(?:te|se) (?:lo |la |los |las )?(?:entregamos|entregaremos|llevamos)|entregaremos|llegaran?)\\b[^.!?]{0,30}\\b' + DIA + '\\b');
  const LLEGA = /\bllegaran?\b[^.;:!?]{0,60}(?:\bsegur[oa]s?\b|a tiempo|puntual|\bintact|sin (?:\w+ )?(?:demora|retraso|atraso|dano|problema)|perfect[oa]s? (?:condiciones|estado)|buen(?:as|) (?:estado|condiciones))|\b(?:will|'ll) (?:\w+ )?(?:arrive|reach|get there|be there)\b[^.;:!?]{0,60}(?:\bsafe|on time|on schedule|\bintact|undamaged|without (?:any )?(?:delay|damage|issue)|(?:perfect|good) condition)|\b(?:ensur\w+|guarante\w+|promis\w+|asegur(?:a|amos|ando)|garantiz(?:a|amos|ando)|prometemos)\b[^.;:!?]{0,60}(?:\btimely\b|on[- ]time|on schedule|\bsafe(?:ly)? (?:and \w+ )?(?:arrival|delivery)|\barriv|\blleg(?:a|ue|ada)|entregas? (?:segur|puntual|a tiempo))|\bkeep\w* (?:\w+ ){0,3}on schedule\b/;
  const CONDICION = /\bdepend|\bsegun\b|\bsujet|especialista|vendedor|\bsi (?:confirmas|la orden|el pedido)|\bif (?:you |the order |your order )?\w*\s?confirm|\bsubject to\b|specialist|\bcotizaci|\bquote|\bantes de las\b|\bbefore \d/;
  let cambio = false;
  const enIngles = /\b(?:the|your|you|we|our|will)\b/.test(m) && !/\b(?:el|la|los|que|tu|para|con|por)\b/.test(m); // el idioma del propio mensaje
  const nuevo = String(msg || '').split(/((?<=[.!?])\s+|\n+)/).map((p, i) => {
    const f = plano(p);
    if (i % 2 || !p || /\?\s*$/.test(f) || CONDICION.test(f) || !(FECHA.test(f) || LLEGA.test(f))) return p;
    const antesNo = f.slice(0, (f.match(FECHA) || f.match(LLEGA)).index + 12);
    if (NO.test(antesNo)) return p;
    if (cambio) return '';
    cambio = true;
    return enIngles ? 'Timing depends on volume and on when you confirm the order, so the team will confirm the exact date with you.'
      : 'El plazo depende del volumen y de cuándo confirmes el pedido; la fecha exacta te la confirma el equipo.';
  }).join('').replace(/[ \t]{2,}/g, ' ').trim();
  if (cambio) return { ...igual, motivo: 'plazo', msg: nuevo };
"""
FIN = '  return igual;\n}'
if sys.argv[1] == 'preparar':
    src = AQUI + '/traba_compromisos_marco.js'; f = open(src, encoding='utf-8').read().replace('\r\n', '\n')
    base = f.split('\n  // 17-dic (ítem 854)')[0].rstrip()
    actual = f.strip()
    viejo = (base if base.endswith('}') and base.endswith(FIN) else base + '\n' + FIN).strip()
    nuevo = viejo[:-len(FIN)].rstrip('\n') + '\n' + REGLA + FIN
    w = api(); n = nodo(w); js = n['parameters']['jsCode']
    json.dump(w, open(ANTES, 'w', encoding='utf-8'), ensure_ascii=False)
    if js.count(actual) == 1: viejo = actual
    assert js.count(viejo) == 1, js.count(viejo)
    n['parameters']['jsCode'] = js.replace(viejo, nuevo); open(src, 'w', encoding='utf-8', newline='').write(nuevo + '\n')
    json.dump(w, open(DESP, 'w', encoding='utf-8'), ensure_ascii=False); print('preparado', w['name'], w['active'])
else:
    a, d, v = json.load(open(ANTES, encoding='utf-8')), json.load(open(DESP, encoding='utf-8')), api()
    assert v['versionId'] == a['versionId'], 'cambió desde preparar'
    ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
    api('PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}})
    v = api()
    print('activo', v['active'], 'cambiaron', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones', v['connections'] == a['connections'], 'ajustes', v['settings'] == a['settings'], 'vivo=probado', nodo(v)['parameters']['jsCode'] == nodo(d)['parameters']['jsCode'])
