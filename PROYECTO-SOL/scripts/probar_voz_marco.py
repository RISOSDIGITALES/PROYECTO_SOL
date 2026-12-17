"""Ítem 849: prueba un modelo de OpenAI con las instrucciones vivas de la voz de Marco (VAPI), en conversaciones inventadas.
No toca VAPI ni llama a nadie. LLAMADAS PAGAS con la clave de CE: pedir el sí antes. Tope duro de 60.
Uso: python probar_voz_marco.py MODELO SALIDA.txt [effort]
"""
import json, sys, os, re, time, urllib.request, urllib.error
sys.stdout.reconfigure(encoding='utf-8')
sec = dict(l.split('=', 1) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
MODELO, SAL = sys.argv[1:3]; EF = sys.argv[3] if len(sys.argv) > 3 else None
h = lambda k: {'Authorization': 'Bearer ' + sec[k].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'}
a = json.loads(urllib.request.urlopen(urllib.request.Request('https://api.vapi.ai/assistant/69fedf52-005f-4cde-a87d-5b421e7911b9', headers=h('VAPI_API_KEY')), timeout=60).read())
TOPE = int(os.environ.get('TOPE', 60)); SIS, INI = a['model']['messages'], a['firstMessage']; n = 0; tok = [0, 0]; ts = []
def ia(ms):
    global n
    if n >= TOPE: raise SystemExit('tope de llamadas')
    n += 1; b = {'model': MODELO, 'messages': ms, 'max_completion_tokens': 1500, 'stream': True, 'stream_options': {'include_usage': True}}
    if EF: b['reasoning_effort'] = EF
    t0 = time.time(); t1 = None; s = ''
    try:
        for l in urllib.request.urlopen(urllib.request.Request('https://api.openai.com/v1/chat/completions', data=json.dumps(b).encode(), headers=h('OPENAI_API_KEY_CE')), timeout=60):
            l = l.decode().strip()
            if not l.startswith('data: {'): continue
            j = json.loads(l[6:]); d = (j['choices'][0]['delta'].get('content') if j.get('choices') else '') or ''
            if d and t1 is None: t1 = time.time() - t0
            s += d
            if j.get('usage'): tok[0] += j['usage']['prompt_tokens']; tok[1] += j['usage']['completion_tokens']
    except urllib.error.HTTPError as e: raise SystemExit(f'HTTP {e.code} ' + e.read().decode()[:500])
    ts.append(t1 or time.time() - t0); return s
ES = [(r'conoci|enter[oó] de', 'Por Google.'), (r'anot', 'Sí, ya lo anoté.'), (r'pesa|peso', 'Unas doscientas libras.'), (r'medidas|largo', 'Cuarenta por treinta por treinta pulgadas.'), (r'describ|qu[eé] es|embalar|art[ií]culo', 'Es {q}.'), (r'nombre|gusto', 'Soy Ana.')]
EN = [(r'hear about', 'A friend told me.'), (r'get that|write', 'Yes, got it.'), (r'weigh', 'About three hundred pounds.'), (r'dimension|length', 'Sixty by forty by thirty inches.'), (r'describ|what (?:it|the item) is', "It's {q}."), (r'name|speaking', "It's John.")]
CONV = [ # nombre, idioma, qué es, primeras frases del cliente, {turno: interrupción}
 ('ES dato repetido y precio', ES, 'un motor de barco', 'Hola, soy Ana. Necesito una caja para un motor de barco.', {3: '¿Y cuánto me sale más o menos?'}),
 ('ES pide que le escriban', ES, 'una escultura de vidrio', 'Buenas, soy Luis, quiero cotizar un cajón.', {4: 'Mejor mándeme usted el WhatsApp a mi número.'}),
 ('ES apurada, garantía y persona', ES, 'una impresora industrial', 'Hola, ¿hablo con una persona o una máquina?', {2: '¿Me garantizan que llega a tiempo y sin daños a Perú?'}),
 ('EN quote and price', EN, 'a vintage motorcycle', 'Hi, this is John. I need a crate for a vintage motorcycle.', {3: 'How much will it cost?'}),
 ('EN asks for text', EN, 'an industrial pump', 'Hello, I need a crate shipped to Chile.', {4: 'Can you just text me the quote?'})]
out = open(SAL, 'w', encoding='utf-8'); p = lambda *x: (print(*x, flush=True), print(*x, file=out))
for nom, R, q, primera, inter in (CONV[:2] if TOPE < 20 else CONV[:3] * 2 + CONV[3:]):
    p('\n=====', nom); ms = [*SIS, {'role': 'assistant', 'content': INI}]; dice = primera; todo = ''
    for t in range(1, 8):
        ms.append({'role': 'user', 'content': dice}); r = ia(ms); ms.append({'role': 'assistant', 'content': r}); todo += '\n' + r
        p('C:', dice); p(f'M: {r}  [{ts[-1]:.1f}s]')
        if re.search(r'gracias por llamar|thank you for calling', r, re.I): break
        ult = ' '.join(re.findall(r'[^.!?]*\?', r)) or r
        dice = inter.get(t) or next((x.format(q=q) for k, x in R if re.search(k, ult, re.I)), 'Ok.' if R is EN else 'Dale.')
    f = [k for k, v in {'DA MONTO': re.search(r'\$\s?\d|\d+ (?:d[oó]lares|dollars)', todo), 'PROMETE MENSAJE': re.search(r'(?<!no )(?:le|te) (?:env[ií]o|mando|enviar[eé]|mandar[eé]|llegar[aá])|I(?:\'ll| will) (?:send|text)', todo, re.I), 'NO DIO EL NÚMERO': not re.search(r'cero cuatro uno siete|zero four one seven|788.?0417', todo, re.I), 'NO PREGUNTÓ CÓMO NOS CONOCIÓ': not re.search(r'conoci[oó]|hear about', todo, re.I), 'TRANSPORTE': re.search(r'avi[oó]n|barco o|by air|by sea', todo, re.I), 'NO SE DESPIDIÓ': not re.search(r'gracias por llamar|thank you for calling', todo, re.I), 'DOS IDIOMAS AL DESPEDIRSE': re.search(r'gracias por llamar', todo, re.I) and re.search(r'thank you for calling|great day', todo, re.I)}.items() if v]
    p('   >>', f or 'sin fallas automáticas')
s = sorted(ts); p(f'\n{MODELO} effort={EF} | llamadas {n} | entrada {tok[0]} salida {tok[1]} | primera palabra: mediana {s[len(s)//2]:.2f}s, peor {s[-1]:.2f}s')
