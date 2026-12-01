"""Parche del 1-dic (ítem 740), para medir CE como caso de estudio de G54 (ítem 739): Marco pregunta «¿cómo nos conociste?».
- 03 Generador IA (J8qbKOF7t4GnhRDT), «🔍 Parsear Respuesta IA»: cuando el cliente acepta la cotización formal (el único
  momento fijo en que el contacto ya puede ser venta), el mensaje de cierre termina con la pregunta en vez de
  «¡Gracias por escribirnos!». En el mensaje siguiente, si la respuesta es corta y no es otra pregunta ni un «ok/gracias»,
  se guarda en los datos (como_nos_conocio + como_nos_conocio_canal: google, forwarder, redes, recomendación,
  cliente que vuelve u otro). Se pregunta una sola vez. No cambia el orden de los pasos (calcProximoPaso no se toca).
- Motor de WhatsApp (zAhV8gEsXD8dCrXq) y de Telegram (HaSG63Q9C2tGOLH3): la nota de actividad del trato en el CRM
  suma «Cómo nos conoció (según el cliente): «…» → canal».
Uso: python parche_marco_como_nos_conocio.py <carpeta_respaldo> [--aplicar]   (sin --aplicar solo muestra qué cambia)
"""
import json, os, re, sys, urllib.request

sec = dict(l.split('=', 1) for l in open(r'C:\SOLANGE RESPALDOS\PROYECTO_SOL GIT RESPALDO\.secrets.local.md', encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
B = 'https://n8n.mdarthurdigital.com/api/v1'
H = {'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json'}
MARCA = '1-dic: como nos conocio'
GEN, WA, TG = 'J8qbKOF7t4GnhRDT', 'zAhV8gEsXD8dCrXq', 'HaSG63Q9C2tGOLH3'


def req(m, p, body=None):
    r = urllib.request.Request(B + p, method=m, headers=H, data=json.dumps(body).encode() if body is not None else None)
    return json.load(urllib.request.urlopen(r))


CAPTURA = r'''
// ''' + MARCA + r''' (ítem 740): se pregunta una sola vez, al aceptar la cotización formal; acá se guarda la respuesta
let origenCapturado = null;
if (datosRecolectados.pregunta_origen === true && !datosRecolectados.como_nos_conocio) {
  const txo = String(ctx.texto || '').trim();
  const no = txo.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const canal = /google|maps|internet|busq|search|buscando|web|pagina|sitio|online/.test(no) ? 'google'
    : /forward|agencia|agente de carga|freight|shipping|logistic|naviera|transitario/.test(no) ? 'forwarder'
    : /facebook|instagram|linkedin|tiktok|redes|social|\bfb\b|\big\b/.test(no) ? 'redes'
    : /recomend|referi|refer|amig|conocid|famil|colega|friend|word of mouth/.test(no) ? 'recomendación'
    : /ya (soy|era|he|habia|trabaje)|cliente|antes|again|before|repeat|previous/.test(no) ? 'cliente que vuelve'
    : 'otro';
  const soloCortesia = /^(ok|okay|oki|vale|gracias|muchas gracias|thanks|thank you|thx|listo|perfecto|dale|bye|adios|chao|bueno|genial|excelente|great|cool|👍|🙏)[\s.!👍🙏]*$/.test(no);
  if (txo && txo.length <= 120 && !/\?/.test(txo) && !(canal === 'otro' && soloCortesia)) {
    datosRecolectados.como_nos_conocio = txo;
    datosRecolectados.como_nos_conocio_canal = canal;
    origenCapturado = { texto: txo, canal };
  }
  datosRecolectados.pregunta_origen = 'respondida';
}
'''

PREGUNTA_ES = "¡Gracias por escribirnos! 👋"
PREGUNTA_EN = "Thanks for reaching out! 👋"
NUEVA_ES = "Por cierto, ¿cómo nos conociste? (Google, un forwarder, redes, una recomendación…)"
NUEVA_EN = "By the way, how did you hear about us? (Google, a forwarder, social media, a referral…)"

NOTA = ('''// ''' + MARCA + ''' (ítem 740)
try { const oc = $('📝 Armar Mensaje Final').item.json.origenCapturado; if (oc && oc.texto) partes.push('Cómo nos conoció (según el cliente): «' + oc.texto + '» → ' + oc.canal + '.'); } catch (e) {}
''')


def parchar_generador(w):
    n = next(x for x in w['nodes'] if x['name'] == '🔍 Parsear Respuesta IA')
    c = n['parameters']['jsCode']
    if MARCA in c:
        return False
    ancla = '// Lead classification'
    assert c.count(ancla) == 1
    c = c.replace(ancla, CAPTURA + '\n' + ancla, 1)
    viejo = ("    ? `Great${nombreAcepta}! A Crating Express specialist will send the formal quote to your email shortly. " + PREGUNTA_EN + "`\n"
             "    : `¡Listo${nombreAcepta}! Un especialista de Crating Express te va a enviar la cotización formal a tu correo en breve. " + PREGUNTA_ES + "`;")
    assert c.count(viejo) == 1, 'no encontré el mensaje de aceptación'
    nuevo = ("    ? `Great${nombreAcepta}! A Crating Express specialist will send the formal quote to your email shortly. ${datosRecolectados.como_nos_conocio ? '" + PREGUNTA_EN + "' : '" + NUEVA_EN + "'}`\n"
             "    : `¡Listo${nombreAcepta}! Un especialista de Crating Express te va a enviar la cotización formal a tu correo en breve. ${datosRecolectados.como_nos_conocio ? '" + PREGUNTA_ES + "' : '" + NUEVA_ES + "'}`;\n"
             "  if (!datosRecolectados.como_nos_conocio && !datosRecolectados.pregunta_origen) datosRecolectados.pregunta_origen = true;  // " + MARCA)
    c = c.replace(viejo, nuevo, 1)
    # Si el mensaje fue la respuesta a la pregunta, Marco agradece con un texto fijo (en la prueba la IA volvía a
    # pedir el correo o cambiaba de idioma).
    ancla2 = 'if (mensaje.length > 3800)'
    assert c.count(ancla2) == 1
    c = c.replace(ancla2, (
        "if (origenCapturado) {  // " + MARCA + "\n"
        "  mensaje = (ctx.idiomaConversacion || 'español') === 'inglés'\n"
        "    ? 'Thanks for letting us know! A Crating Express specialist will be in touch shortly. 👋'\n"
        "    : '¡Gracias por contarnos! Un especialista de Crating Express te escribe en breve. 👋';\n"
        "}\n") + ancla2, 1)
    c2 = re.sub(r'(\n\s*)nuevoEstado,(\s*\n\s*nuevoHistorial)', r'\1nuevoEstado,\1origenCapturado,\2', c, count=1)
    assert c2 != c, 'no encontré el return'
    n['parameters']['jsCode'] = c2
    return True


def parchar_nota(w, nombre):
    n = next(x for x in w['nodes'] if x['name'] == nombre)
    c = n['parameters']['jsCode']
    if MARCA in c:
        return False
    m = re.search(r"\n(const )?contenido = partes\.length \? partes\.join\(' '\) : null;", c)
    assert m, nombre
    n['parameters']['jsCode'] = c[:m.start()] + '\n' + NOTA + c[m.start():]
    return True


def guardar(wid, w):
    cuerpo = {k: w[k] for k in ('name', 'nodes', 'connections')}
    cuerpo['settings'] = {k: v for k, v in (w.get('settings') or {}).items() if k in ('executionOrder', 'saveManualExecutions', 'callerPolicy', 'errorWorkflow', 'timezone', 'saveDataErrorExecution', 'saveDataSuccessExecution', 'saveExecutionProgress', 'executionTimeout')}
    req('PUT', f'/workflows/{wid}', cuerpo)


if __name__ == '__main__':
    resp, aplicar = sys.argv[1], '--aplicar' in sys.argv
    for wid, f in ((GEN, parchar_generador), (WA, lambda w: parchar_nota(w, '📝 Preparar Nota Actividad (CRM Marco)')),
                   (TG, lambda w: parchar_nota(w, '📝 Preparar Nota Actividad (CRM Telegram)'))):
        w = req('GET', f'/workflows/{wid}')
        json.dump(w, open(os.path.join(resp, f'antes_como_nos_conocio_{wid}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        cambio = f(w)
        print(wid, w['name'], '| activo:', w['active'], '| cambia:', cambio)
        if cambio and aplicar:
            guardar(wid, w)
            print('   aplicado; activo después:', req('GET', f'/workflows/{wid}')['active'])
