"""19-dic (ítem 865): pedido de Don Marc. En la FAQ del bot-config de CE, «Sí, trabajamos rápido.» pasa a
«Sí, entregamos a tiempo, según el volumen y la hora de confirmación de la orden.» Con el sí de la usuaria.
Uso: python entregas_a_tiempo_ce.py   — respalda la FAQ anterior en respaldos-locales/."""
import json, sys, os, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
S = {l.split('=', 1)[0]: l.split('=', 1)[1].strip() for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8') if '=' in l and re.match(r'^[A-Z]', l)}
G = 'https://apigrowth.mdarthurdigital.com'
def g54(m, p, body=None, tok=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'diag'}
    if tok: h['Authorization'] = 'Bearer ' + tok
    return json.loads(urllib.request.urlopen(urllib.request.Request(G + p, method=m, data=json.dumps(body).encode() if body is not None else None, headers=h), timeout=90).read())
VIEJO, NUEVO = 'Sí, trabajamos rápido. Podemos entregar', 'Sí, entregamos a tiempo, según el volumen y la hora de confirmación de la orden. Podemos entregar'
bot = g54('GET', '/api/n8n/companies/1/bot-config', tok=S['G54_AGENT_TOKEN'])
assert bot['faqs'].count(VIEJO) == 1
json.dump(bot, open(os.path.join(RES, 'g54-empresa1-botconfig-antes-a-tiempo-2026-12-19.json'), 'w', encoding='utf-8'), ensure_ascii=False)
t = g54('POST', '/api/auth/login', {'email': 'master@growth54.local', 'password': S['G54_MASTER_PASSWORD']})['access_token']
g54('POST', '/api/auth/switch-company', {'company_id': 1}, t)
print('ok:', g54('PUT', '/api/whatsapp/config', {'faqs': bot['faqs'].replace(VIEJO, NUEVO)}, t).get('ok'))
b2 = g54('GET', '/api/n8n/companies/1/bot-config', tok=S['G54_AGENT_TOKEN'])
print('cambió:', sorted(k for k in bot if bot[k] != b2.get(k) and k != 'updated_at'), '| nueva frase:', NUEVO in b2['faqs'], '| vieja:', VIEJO in b2['faqs'])
