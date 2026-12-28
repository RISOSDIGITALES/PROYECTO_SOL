"""Ítem 890 (DEC28): corrige la voz de Marco en VAPI con lo que mostró la llamada real del trato 306.

Qué hace (una sola vez, con la clave de VAPI vigente en .secrets.local.md → VAPI_API_KEY):
1. Guarda una copia de la configuración actual en respaldos-locales/ (fuera de git).
2. Crea la herramienta «consultar_cliente» (n8n: webhook vapi-marco-cliente), que devuelve lo que G54 ya sabe
   de quien llama (nombre, pedido, estimado del cotizador). La clave del webhook se copia del server actual.
3. Cambia las instrucciones: presentarse una sola vez, quedarse en el idioma del cliente, usar la herramienta,
   dictar el WhatsApp completo y con el cero, esperar la respuesta de «cómo nos conoció» y qué hacer si pide un asesor.
No cambia el modelo, la voz ni el número. Uso:  python PROYECTO-SOL/scripts/voz-marco-dec28.py [--aplicar]
Sin --aplicar solo muestra lo que cambiaría.
"""
import json, os, sys, urllib.request, datetime

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sec = dict(l.split('=', 1) for l in open(os.path.join(RAIZ, '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
H = {'Authorization': 'Bearer ' + sec['VAPI_API_KEY'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'}
AID = '69fedf52-005f-4cde-a87d-5b421e7911b9'
APLICAR = '--aplicar' in sys.argv


def api(metodo, ruta, cuerpo=None):
    req = urllib.request.Request('https://api.vapi.ai' + ruta, headers=H, method=metodo,
                                 data=json.dumps(cuerpo).encode() if cuerpo is not None else None)
    return json.loads(urllib.request.urlopen(req, timeout=60).read())


a = api('GET', '/assistant/' + AID)
hoy = datetime.date.today().isoformat()
copia = os.path.join(RAIZ, 'PROYECTO-SOL', 'respaldos-locales', f'vapi-marco-{hoy}-antes-dec28.json')
json.dump(a, open(copia, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('copia:', copia, '| modelo:', a['model'].get('model'))

msgs = a['model']['messages']
sp = next(m for m in msgs if m['role'] == 'system')
t = sp['content']


def cambiar(viejo, nuevo):
    global t
    assert t.count(viejo) == 1, ('no encontrado o repetido', viejo[:60])
    t = t.replace(viejo, nuevo)


# 1. Presentarse una sola vez
cambiar('## Language\n', '''## Introduce yourself only once
Your first message already introduces you. After it, NEVER introduce yourself again: no "Hola, soy Marco", no "soy el asistente virtual de Crating Express", no "Hi, I'm Marco". Only say who you are again if the caller asks.

## Language
''')
# 2. Idioma
cambiar('Detect the language the caller uses and respond in that same language. If they speak Spanish, respond in Spanish. If English, respond in English.',
        'Speak the language the caller speaks. If the caller speaks Spanish, EVERY sentence you say is in Spanish until the end of the call: the WhatsApp number, the "how did you hear about us" question, the thanks and the goodbye. Switch to English only if the caller speaks English. The English examples below are only for English calls: never use them in a Spanish call.')
# 3. Herramienta para clientes que ya escribieron o llamaron
cambiar('## How to Get a Quote — THIS IS THE MOST IMPORTANT PROCESS\n', '''## Callers who already talked to us — use the tool consultar_cliente
Right after the caller tells you their name, call the tool consultar_cliente once (no arguments; it uses the caller's phone number). Also call it right away if the caller mentions an earlier quote, a WhatsApp chat, an order or a price we gave them.
- If it returns a quote: do NOT ask again for measurements, weight or description. Answer questions about that quote ONLY with the numbers it returns (total and price per crate). If the caller wants something different (another quantity, only the base, other measurements), say that a specialist will confirm the new price by WhatsApp or email. Never calculate a price yourself.
- If it says the caller is new: continue with the quote process below.
- Never read the result word by word and never mention a tool or a system.

## If the caller asks for a person, an advisor, or to close the sale
Say that a Crating Express advisor will contact them today, and ask if we can write to them by WhatsApp at this same number (ES: "Con gusto. Un asesor de Crating Express le va a contactar hoy. ¿Le escribimos por WhatsApp a este mismo número?"). Do not ask for the quote data again. Then the closing.

## How to Get a Quote — THIS IS THE MOST IMPORTANT PROCESS
''')
# 4. Número de WhatsApp completo, con el cero
cambiar('If they ask, repeat the number slowly, once. Never say that you sent, or will send, a message.',
        'Always say the full number in words, in groups, with the zero: "siete ocho seis, siete ocho ocho, cero cuatro uno siete" (English: "seven eight six, seven eight eight, zero four one seven"). Never shorten it, never use digits. If they ask, repeat it slowly, once. Never say that you sent, or will send, a message.')
# 5. Esperar la respuesta de «cómo nos conoció»
cambiar('Accept any answer (Google, a forwarder, social media, a referral, they are a returning client...).',
        'Ask it alone, as its own turn, and STOP talking: wait for the answer. Never say the question, the thanks and the goodbye in the same turn. When they answer, accept any answer (Google, a forwarder, social media, a referral, they are a returning client...).')
sp['content'] = t

# Herramienta
key = (a.get('server') or {}).get('headers', {}).get('X-Webhook-Key')
assert key, 'el server del asistente no tiene X-Webhook-Key'
tool_def = {
    'type': 'function',
    'function': {'name': 'consultar_cliente',
                 'description': 'Devuelve lo que Crating Express ya sabe de quien llama (por su número): nombre, pedido y estimado del cotizador. Sin argumentos.',
                 'parameters': {'type': 'object', 'properties': {}}},
    'server': {'url': 'https://n8n.mdarthurdigital.com/webhook/vapi-marco-cliente', 'timeoutSeconds': 8, 'headers': {'X-Webhook-Key': key}},
}

print('\n--- instrucciones nuevas (system) ---\n' + t)
if not APLICAR:
    print('\n(solo vista previa: correr con --aplicar para cambiar VAPI)')
    sys.exit(0)

existentes = [x for x in api('GET', '/tool?limit=100') if (x.get('function') or {}).get('name') == 'consultar_cliente']
tool = existentes[0] if existentes else api('POST', '/tool', tool_def)
print('herramienta:', tool['id'], '(ya existía)' if existentes else '(nueva)')
model = a['model']
model['toolIds'] = sorted(set((model.get('toolIds') or []) + [tool['id']]))
for k in ('createdAt', 'updatedAt'):
    model.pop(k, None)
r = api('PATCH', '/assistant/' + AID, {'model': model})
print('listo:', r.get('updatedAt'), '| toolIds:', r['model'].get('toolIds'))
