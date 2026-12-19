"""Saca los comentarios de Don Marc de la entrada más reciente del RESUMEN DIARIO (habilidad comentarios-don-marc).
Uso: python3 negritas.py "<ruta del archivo que guardó Notion>"   (o un .txt/.md con el texto pegado)
Solo lee. Imprime las propiedades «VB Mc» y «Comnts Mc» y cada negrita con la frase a la que responde.
Ya quita la «o» suelta del principio, junta las repetidas e ignora «PVC»."""
import json, re, sys, html
sys.stdout.reconfigure(encoding='utf-8')
crudo = open(sys.argv[1], encoding='utf-8').read()
try:
    t = json.loads(crudo).get('text', crudo)
except ValueError:
    t = crudo
props = {}
m = re.search(r'<properties>\s*(\{.*?\})\s*</properties>', t, re.S)
if m:
    try: props = json.loads(m.group(1))
    except ValueError: pass
c = t.find('<content>'); cuerpo = t[c + 9:] if c != -1 else t
fin = cuerpo.find('////'); entrada = cuerpo[:fin] if fin != -1 else cuerpo[:8000]
fecha = re.match(r'\s*([A-Z]{3}\d{1,2})', re.sub(r'<[^>]+>', '', entrada))
print('ENTRADA:', fecha.group(1) if fecha else '(sin fecha al principio)')
print('VB Mc:', props.get('VB Mc') or '(vacío)')
print('Comnts Mc:', props.get('Comnts Mc') or '(vacío)')
negr = list(re.finditer(r'<(b|strong)>(.*?)</\1>|\*\*(.+?)\*\*', entrada, re.S))
limpio = lambda s: html.unescape(re.sub(r'<br\s*/?>', ' ', re.sub(r'<(?!br)[^>]+>', '', s))).strip()
vistos, otros, previo = [], [], 0
for n in negr:
    txt = limpio(n.group(2) or n.group(3))
    txt = re.sub(r'^o(?=[A-ZÁÉÍÓÚ¿?!¡.]|\s)', '', txt).strip()  # el tic de la «o» suelta
    antes = limpio(entrada[previo:n.start()]); previo = n.end()
    if not txt or re.fullmatch(r'(?i)(o\s*)?pvc\.?', txt): continue
    frase = re.split(r'(?<=[.!?])\s+', antes)[-1][-160:] if antes else '(inicio)'
    if re.fullmatch(r"(?i)(ok|bien(\s*sol)?|muy bien|gracias.*|bien\s*sol\W*|excelente\W*)", txt.replace('..', '.')):
        vistos.append(txt)
    else:
        otros.append((txt, frase))
print('NEGRITAS DE VISTO BUENO:', ', '.join(dict.fromkeys(vistos)) or 'ninguna')
print('NEGRITAS PARA ORDENAR (pregunta, pedido o dudoso):' if otros else 'NEGRITAS PARA ORDENAR: ninguna')
for i, (txt, frase) in enumerate(otros, 1):
    print(f'{i}. «{txt}»  — responde a: «…{frase}»')
