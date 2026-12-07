"""Tanda 9 del sitio de CE (hallazgo 29): texto alternativo de imágenes que se leen de la biblioteca de medios
(galerías e imágenes destacadas de entradas). No toca ninguna página: solo el campo alt_text de cada imagen.

Uso:
  python -X utf8 alt-media-wp-ce.py copia   -> guarda cada ficha tal como está (solo lectura)
  python -X utf8 alt-media-wp-ce.py ver     -> muestra qué cambiaría
  python -X utf8 alt-media-wp-ce.py hacer   -> cambia el alt_text y comprueba que nada más de la ficha cambió
"""
import json, sys, time, urllib.request

R = 'C:/SOLANGE RESPALDOS/PROYECTO_SOL GIT RESPALDO'
BK = R + '/respaldos-wp-ce/2026-12-07_0808'
g = {'__file__': R + '/PROYECTO-SOL/scripts/respaldo-wp-ce.py'}
exec(open(g['__file__'], encoding='utf-8').read().split('DEST =')[0], g)
AUTH, B = g['AUTH'], g['B']

# id: (texto en español, texto en inglés para TranslatePress)
ALT = {
    16823: ('Cajas de madera a medida en un taller', 'Custom wooden crates in a workshop'),
    16020: ('Caja de madera abierta con una pintura enmarcada', 'Open wooden crate with a framed painting'),
    16211: ('Caja de madera cerrada para obras de arte', 'Closed wooden crate for artwork'),
    16212: ('Caja de madera de pino para obras de arte en un taller', 'Pine wooden crate for artwork in a workshop'),
    16493: ('Cajones de madera para embalaje militar en un depósito', 'Wooden crates for military packaging in a warehouse'),
    16196: ('Proyectiles sobre una base de madera para su embalaje', 'Shells on a wooden base for packaging'),
    16195: ('Pieza larga envuelta en plástico sobre un patín de madera', 'Long item wrapped in plastic on a wooden skid'),
    16189: ('Caja militar verde con asas de cuerda', 'Green military box with rope handles'),
    16188: ('Equipo militar envuelto en plástico dentro de una caja de madera', 'Military equipment wrapped in plastic inside a wooden crate'),
    16184: ('Equipo envuelto en barrera de aluminio dentro de una jaula de madera', 'Equipment wrapped in a foil barrier inside a wooden crate'),
    16151: ('Equipo envuelto en plástico termocontraíble sobre una base de madera', 'Equipment in shrink wrap on a wooden base'),
    16150: ('Maquinaria envuelta en plástico sobre un palé de madera', 'Machinery wrapped in plastic on a wooden pallet'),
    16149: ('Equipos envueltos en barrera de aluminio sobre bases de madera', 'Equipment wrapped in a foil barrier on wooden bases'),
}
COPIA = BK + '/media_antes_tanda9.json'
IGNORAR = {'alt_text', 'modified', 'modified_gmt', '_links'}


def req(path, data=None):
    url = B + path + ('&' if '?' in path else '?') + 'nc=%d' % time.time()
    body = json.dumps(data).encode() if data is not None else None
    r = urllib.request.Request(url, data=body, method='POST' if data is not None else 'GET',
                               headers={'Authorization': AUTH, 'User-Agent': 'respaldo-local', 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=90))


def ficha(i):
    return req(f'/wp/v2/media/{i}?context=edit')


accion = sys.argv[1]
if accion == 'copia':
    d = {str(i): ficha(i) for i in ALT}
    json.dump(d, open(COPIA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('copia de', len(d), 'fichas en', COPIA)
    sys.exit()
antes = json.load(open(COPIA, encoding='utf-8'))
ok = True
for i, (es, en) in ALT.items():
    a = antes[str(i)]
    if a['alt_text'] != '':
        print('FALLA', i, 'ya tenía texto:', repr(a['alt_text']), '; no se toca'); ok = False; continue
    if accion == 'ver':
        print('OK  ', i, a['source_url'].split('/uploads/')[1], '->', es)
        continue
    req(f'/wp/v2/media/{i}', {'alt_text': es})
    d = ficha(i)
    dif = [k for k in set(a) | set(d) if k not in IGNORAR and a.get(k) != d.get(k)]
    bien = d['alt_text'] == es and not dif
    ok &= bien
    print('OK  ' if bien else 'FALLA', i, repr(d['alt_text']), 'otros campos cambiados:' if dif else '', dif or '')
print('\nRESULTADO:', 'TODO BIEN' if ok else 'HAY FALLAS')
