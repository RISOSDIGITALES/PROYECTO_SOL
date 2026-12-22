"""22-dic (ítem 874): la propuesta de valor del perfil de CE en G54 pasa a decir lo mismo que la FAQ nueva (ítem 872,
texto del correo de Lea). Con el sí de la usuaria. Uso: python propuesta_valor_dia_siguiente_ce.py [aplicar]"""
import json, sys, os, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
S = {l.split('=', 1)[0]: l.split('=', 1)[1].strip() for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8') if '=' in l and re.match(r'^[A-Z]', l)}
G = 'https://apigrowth.mdarthurdigital.com'
def g54(m, p, body=None, tok=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'diag'}
    if tok: h['Authorization'] = 'Bearer ' + tok
    return json.loads(urllib.request.urlopen(urllib.request.Request(G + p, method=m, data=json.dumps(body).encode() if body is not None else None, headers=h), timeout=90).read() or b'null')
ag = S['G54_AGENT_TOKEN']
perfil = g54('GET', '/api/n8n/companies/1', tok=ag)['data']
VIEJO = 'entregas el mismo día según el volumen y la hora de confirmación'
NUEVO = 'entrega usualmente al día siguiente de la confirmación (el mismo día, sujeto a confirmación según la cantidad de unidades y la complejidad de la orden)'
vp = perfil['value_proposition']; assert vp.count(VIEJO) == 1, vp
print('otros campos del perfil con «mismo día»:', [k for k, v in perfil.items() if k != 'value_proposition' and isinstance(v, str) and re.search(r'mismo d[ií]a|same.day', v, re.I)])
nvp = vp.replace(VIEJO, NUEVO); print('nueva:', nvp)
if sys.argv[1:] != ['aplicar']: sys.exit()
json.dump(perfil, open(os.path.join(RES, 'g54-empresa1-perfil-antes-dia-siguiente-2026-12-22.json'), 'w', encoding='utf-8'), ensure_ascii=False)
t = g54('POST', '/api/auth/login', {'email': 'master@growth54.local', 'password': S['G54_MASTER_PASSWORD']})['access_token']
g54('POST', '/api/auth/switch-company', {'company_id': 1}, t)
g54('PATCH', '/api/company-profile', {'value_proposition': nvp}, t)
p2 = g54('GET', '/api/n8n/companies/1', tok=ag)['data']
print('cambió:', sorted(k for k in set(perfil) | set(p2) if perfil.get(k) != p2.get(k) and k != 'updated_at'), '| ok:', p2['value_proposition'] == nvp)
