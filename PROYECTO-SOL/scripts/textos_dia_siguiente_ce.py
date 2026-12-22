"""22-dic (ítem 875): descripción y objetivo del perfil de CE, y FAQ y resumen de la estrategia de redes, pasan a decir
lo mismo que la FAQ nueva (ítem 872, correo de Lea). Con el sí de la usuaria. Uso: python textos_dia_siguiente_ce.py [aplicar]"""
import json, sys, os, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
S = {l.split('=', 1)[0]: l.split('=', 1)[1].strip() for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8') if '=' in l and re.match(r'^[A-Z]', l)}
G = 'https://apigrowth.mdarthurdigital.com'
def g54(m, p, body=None, tok=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'diag'}
    if tok: h['Authorization'] = 'Bearer ' + tok
    return json.loads(urllib.request.urlopen(urllib.request.Request(G + p, method=m, data=json.dumps(body).encode() if body is not None else None, headers=h), timeout=90).read() or b'null')
COND = 'sujeto a confirmación según la cantidad de unidades y la complejidad de la orden'
PERFIL = {
  'description': ('con entregas el mismo día según el volumen y la hora en que se confirma la orden,',
                  f'con entrega usualmente al día siguiente de la confirmación (el mismo día, {COND}),'),
  'primary_goal': ('con entregas el mismo día según el volumen y la hora de confirmación,',
                   f'con entrega usualmente al día siguiente de la confirmación (el mismo día, {COND}),'),
}
EST_RESUMEN = ('entrega el mismo día (según volumen y hora de confirmación)', f'entrega usualmente al día siguiente de la confirmación (el mismo día, {COND})')
EST_FAQ = ('Sí, dentro de Doral y Miami-Dade, según el volumen y la hora de confirmación: si confirmas antes de las 10 am, puede salir el mismo día.',
           'Con la confirmación (el pago), la orden se entrega usualmente al día siguiente o lo más pronto posible. La entrega el mismo día o al día siguiente está sujeta a confirmación, especialmente según la cantidad de unidades y la complejidad de la orden.')
SKIP = ['id', 'created_at', 'updated_at', 'generated_at', 'generated_by', 'link_origen', 'link_resuelto']
def cambiar(txt, viejo, nuevo):
    assert txt.count(viejo) == 1, (viejo, txt.count(viejo)); return txt.replace(viejo, nuevo)
ag = S['G54_AGENT_TOKEN']
perfil = g54('GET', '/api/n8n/companies/1', tok=ag)['data']
est = g54('GET', '/api/n8n/companies/1/rrss/estrategia', tok=ag)['data']
nperfil = {k: cambiar(perfil[k], v, n) for k, (v, n) in PERFIL.items()}
faq = [i for i, f in enumerate(est['faqs']) if f.get('a') == EST_FAQ[0]]; assert len(faq) == 1, faq
nest = {k: v for k, v in est.items() if k not in SKIP}
for k in ['fecha_inicio', 'fecha_fin']:
    if nest.get(k): nest[k] = str(nest[k])[:10]
nest['company_id'] = 1
nest['resumen_estrategico'] = cambiar(est['resumen_estrategico'], *EST_RESUMEN)
nest['faqs'] = [dict(f, a=EST_FAQ[1]) if i == faq[0] else f for i, f in enumerate(est['faqs'])]
print('todo encontrado una sola vez')
if sys.argv[1:] != ['aplicar']: sys.exit()
json.dump({'perfil': perfil, 'estrategia': est}, open(os.path.join(RES, 'g54-empresa1-antes-textos-dia-siguiente-2026-12-22.json'), 'w', encoding='utf-8'), ensure_ascii=False)
t = g54('POST', '/api/auth/login', {'email': 'master@growth54.local', 'password': S['G54_MASTER_PASSWORD']})['access_token']
g54('POST', '/api/auth/switch-company', {'company_id': 1}, t)
g54('PATCH', '/api/company-profile', nperfil, t)
print('estrategia', g54('POST', '/api/agent/rrss/estrategia', nest, ag).get('ok'))
p2 = g54('GET', '/api/n8n/companies/1', tok=ag)['data']; e2 = g54('GET', '/api/n8n/companies/1/rrss/estrategia', tok=ag)['data']
dif = lambda a, b: sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k) and k not in ('updated_at', 'generated_at'))
print('perfil cambió:', dif(perfil, p2), all(p2[k] == v for k, v in nperfil.items()))
print('estrategia cambió:', dif(est, e2), e2['resumen_estrategico'] == nest['resumen_estrategico'], e2['faqs'] == nest['faqs'])
