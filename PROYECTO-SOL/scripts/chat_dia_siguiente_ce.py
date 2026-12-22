"""22-dic (ítem 876): en el bot-config de CE, la línea «Servicio el mismo día…antes de las 10 am» de las instrucciones
y la FAQ «¿Cuánto tiempo tardan en fabricar?» pasan a decir lo mismo que la FAQ nueva (ítem 872). Con el sí de la usuaria.
Uso: python chat_dia_siguiente_ce.py [aplicar]"""
import json, sys, os, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales')
S = {l.split('=', 1)[0]: l.split('=', 1)[1].strip() for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8') if '=' in l and re.match(r'^[A-Z]', l)}
G = 'https://apigrowth.mdarthurdigital.com'
def g54(m, p, body=None, tok=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'diag'}
    if tok: h['Authorization'] = 'Bearer ' + tok
    return json.loads(urllib.request.urlopen(urllib.request.Request(G + p, method=m, data=json.dumps(body).encode() if body is not None else None, headers=h), timeout=90).read() or b'null')
PROMPT = ('- Servicio el mismo día según el volumen y la hora de confirmación (por ejemplo, confirmando antes de las 10 am), sin cargo adicional por urgencia',
          '- Con la confirmación (el pago), entrega usualmente al día siguiente o lo más pronto posible; el mismo día o al día siguiente, sujeto a confirmación según la cantidad de unidades y la complejidad de la orden. Sin cargo adicional por urgencia')
FAQ = ('R: Dependiendo del volumen, entregamos el mismo día o al día siguiente.',
       'R: Con la confirmación (el pago), la orden se entrega usualmente al día siguiente o lo más pronto posible, según la cantidad de unidades y la complejidad de la orden.')
def cambiar(txt, viejo, nuevo):
    assert txt.count(viejo) == 1, (viejo, txt.count(viejo)); return txt.replace(viejo, nuevo)
ag = S['G54_AGENT_TOKEN']
bot = g54('GET', '/api/n8n/companies/1/bot-config', tok=ag)
nuevo = {'system_prompt': cambiar(bot['system_prompt'], *PROMPT), 'faqs': cambiar(bot['faqs'], *FAQ)}
print('todo encontrado una sola vez')
if sys.argv[1:] != ['aplicar']: sys.exit()
json.dump(bot, open(os.path.join(RES, 'g54-empresa1-botconfig-antes-chat-dia-siguiente-2026-12-22.json'), 'w', encoding='utf-8'), ensure_ascii=False)
t = g54('POST', '/api/auth/login', {'email': 'master@growth54.local', 'password': S['G54_MASTER_PASSWORD']})['access_token']
g54('POST', '/api/auth/switch-company', {'company_id': 1}, t)
print('ok:', g54('PUT', '/api/whatsapp/config', nuevo, t).get('ok'))
b2 = g54('GET', '/api/n8n/companies/1/bot-config', tok=ag)
print('cambió:', sorted(k for k in bot if bot[k] != b2.get(k) and k != 'updated_at'), all(b2[k] == v for k, v in nuevo.items()),
      '| restos «antes de las 10»:', 'antes de las 10' in b2['system_prompt'] + b2['faqs'])
