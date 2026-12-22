"""22-dic: tras la reunión con Don Marc, la respuesta de la FAQ «¿Hacen entrega el mismo día?» del bot-config de CE
pasa a ser el texto del correo de Lea Sandoval (Procesamiento de Órdenes). Con el sí de la usuaria.
Uso: python entregas_dia_siguiente_ce.py   — respalda la FAQ anterior en respaldos-locales/."""
import json, sys, os, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
S = {l.split('=', 1)[0]: l.split('=', 1)[1].strip() for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8') if '=' in l and re.match(r'^[A-Z]', l)}
G = 'https://apigrowth.mdarthurdigital.com'
def g54(m, p, body=None, tok=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'diag'}
    if tok: h['Authorization'] = 'Bearer ' + tok
    return json.loads(urllib.request.urlopen(urllib.request.Request(G + p, method=m, data=json.dumps(body).encode() if body is not None else None, headers=h), timeout=90).read())
bot = g54('GET', '/api/n8n/companies/1/bot-config', tok=S['G54_AGENT_TOKEN'])
m = re.search(r'(P: ¿Hacen entrega el mismo día\?\nR: )(.*?)(\n\n)', bot['faqs'], re.S)
assert m and 'entregamos a tiempo' in m.group(2)
NUEVO = ('Con la confirmación (el pago), la orden se entrega usualmente al día siguiente o lo más pronto posible. '
         'La entrega el mismo día o al día siguiente está sujeta a confirmación, especialmente según la cantidad de unidades y la complejidad de la orden.')
json.dump(bot, open(os.path.join(RES, 'g54-empresa1-botconfig-antes-dia-siguiente-2026-12-22.json'), 'w', encoding='utf-8'), ensure_ascii=False)
faqs = bot['faqs'][:m.start(2)] + NUEVO + bot['faqs'][m.end(2):]
t = g54('POST', '/api/auth/login', {'email': 'master@growth54.local', 'password': S['G54_MASTER_PASSWORD']})['access_token']
g54('POST', '/api/auth/switch-company', {'company_id': 1}, t)
print('ok:', g54('PUT', '/api/whatsapp/config', {'faqs': faqs}, t).get('ok'))
b2 = g54('GET', '/api/n8n/companies/1/bot-config', tok=S['G54_AGENT_TOKEN'])
print('cambió:', sorted(k for k in bot if bot[k] != b2.get(k) and k != 'updated_at'), '| nueva:', NUEVO in b2['faqs'], '| vieja:', 'entregamos a tiempo' in b2['faqs'])
