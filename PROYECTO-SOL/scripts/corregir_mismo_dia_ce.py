"""18-dic (ítem 863): los 6 textos de Crating Express en G54 que ofrecían el «mismo día» sin condición pasan a decir
que depende del volumen y de la hora de confirmación (como ya decía la FAQ principal). Con el sí de la usuaria.
Perfil: PATCH /api/company-profile · instrucciones del agente: PUT /api/whatsapp/config · estrategia: se reenvía
completa por POST /api/agent/rrss/estrategia (mismo método que «Guardar Línea Base» del Strategist).
Uso: python corregir_mismo_dia_ce.py [probar|aplicar]   — respalda todo en respaldos-locales/ antes de escribir."""
import json, sys, os, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales'); ET = 'ce-mismo-dia-2026-12-18'
S = {l.split('=', 1)[0]: l.split('=', 1)[1].strip() for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8') if '=' in l and re.match(r'^[A-Z]', l)}
G = 'https://apigrowth.mdarthurdigital.com'

def g54(m, p, body=None, tok=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'diag'}
    if tok: h['Authorization'] = 'Bearer ' + tok
    r = urllib.request.Request(G + p, method=m, data=json.dumps(body).encode() if body is not None else None, headers=h)
    return json.loads(urllib.request.urlopen(r, timeout=90).read() or 'null')

PERFIL = {
  'description': ('con entregas el mismo día, lo que nos posiciona', 'con entregas el mismo día según el volumen y la hora en que se confirma la orden, lo que nos posiciona'),
  'value_proposition': ('entregas el mismo dia y madera', 'entregas el mismo día según el volumen y la hora de confirmación, y madera'),
  'primary_goal': ('con entregas el mismo dia y cumplimiento', 'con entregas el mismo día según el volumen y la hora de confirmación, y cumplimiento'),
}
PROMPT = ('- Servicio el mismo día disponible, sin cargo adicional por urgencia',
          '- Servicio el mismo día según el volumen y la hora de confirmación (por ejemplo, confirmando antes de las 10 am), sin cargo adicional por urgencia')
EST_RESUMEN = ('entrega el mismo día y certificación', 'entrega el mismo día (según volumen y hora de confirmación) y certificación')
EST_FAQ = ('Sí, ofrecemos entregas el mismo día dentro del área de Doral y Miami‑Dade.',
           'Sí, dentro de Doral y Miami-Dade, según el volumen y la hora de confirmación: si confirmas antes de las 10 am, puede salir el mismo día.')
SKIP = ['id', 'created_at', 'updated_at', 'generated_at', 'generated_by', 'link_origen', 'link_resuelto']

def cambiar(txt, viejo, nuevo):
    assert txt.count(viejo) == 1, (viejo, txt.count(viejo)); return txt.replace(viejo, nuevo)

agente = S['G54_AGENT_TOKEN']
perfil = g54('GET', '/api/n8n/companies/1', tok=agente)['data']
bot = g54('GET', '/api/n8n/companies/1/bot-config', tok=agente)
est = g54('GET', '/api/n8n/companies/1/rrss/estrategia', tok=agente)['data']
nperfil = {k: cambiar(perfil[k], v, n) for k, (v, n) in PERFIL.items()}
nprompt = cambiar(bot['system_prompt'], *PROMPT)
faq = [i for i, f in enumerate(est['faqs']) if f.get('a') == EST_FAQ[0]]; assert len(faq) == 1, faq
nest = {k: v for k, v in est.items() if k not in SKIP}
for k in ['fecha_inicio', 'fecha_fin']:
    if nest.get(k): nest[k] = str(nest[k])[:10]
nest['company_id'] = 1
nest['resumen_estrategico'] = cambiar(est['resumen_estrategico'], *EST_RESUMEN)
nest['faqs'] = [dict(f, a=EST_FAQ[1]) if i == faq[0] else f for i, f in enumerate(est['faqs'])]
print('todo encontrado una sola vez')
if sys.argv[1:] != ['aplicar']: sys.exit()

json.dump({'perfil': perfil, 'bot_config': bot, 'estrategia': est}, open(os.path.join(RES, f'g54-empresa1-antes-{ET}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
t = g54('POST', '/api/auth/login', {'email': 'master@growth54.local', 'password': S['G54_MASTER_PASSWORD']})['access_token']
g54('POST', '/api/auth/switch-company', {'company_id': 1}, t)
print('perfil', g54('PATCH', '/api/company-profile', nperfil, t) is not None)
print('instrucciones', g54('PUT', '/api/whatsapp/config', {'system_prompt': nprompt}, t))
print('estrategia', g54('POST', '/api/agent/rrss/estrategia', nest, agente).get('ok'))

# Verificación: solo cambió lo pedido
p2 = g54('GET', '/api/n8n/companies/1', tok=agente)['data']; b2 = g54('GET', '/api/n8n/companies/1/bot-config', tok=agente)
e2 = g54('GET', '/api/n8n/companies/1/rrss/estrategia', tok=agente)['data']
dif = lambda a, b: sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k) and k not in ('updated_at', 'generated_at'))
print('perfil cambió:', dif(perfil, p2), all(p2[k] == v for k, v in nperfil.items()))
print('instrucciones cambiaron:', dif(bot, b2), b2['system_prompt'] == nprompt)
print('estrategia cambió:', dif(est, e2), e2['resumen_estrategico'] == nest['resumen_estrategico'], e2['faqs'] == nest['faqs'])
