"""Tanda 5 del sitio de CE: corrige enlaces malos dentro del contenido de páginas y entradas.

Uso:
  python -X utf8 enlaces-wp-ce.py copia [tanda5|tanda7] -> guarda el estado actual (solo lectura)
  python -X utf8 enlaces-wp-ce.py ver  <paso>      -> muestra qué cambiaría, sin tocar nada
  python -X utf8 enlaces-wp-ce.py hacer <paso>     -> aplica el paso y comprueba el resultado

Cada cambio reemplaza un texto exacto (con la cantidad de apariciones esperada) y después
comprueba que el contenido guardado sea idéntico al previsto: lo único distinto es el enlace.
Nunca se usa para formularios de Contact Form 7 (eso solo desde el panel).
"""
import json, sys, time, urllib.request

R = 'C:/SOLANGE RESPALDOS/PROYECTO_SOL GIT RESPALDO'
BK = R + '/respaldos-wp-ce/2026-12-07_0808'
g = {'__file__': R + '/PROYECTO-SOL/scripts/respaldo-wp-ce.py'}
exec(open(g['__file__'], encoding='utf-8').read().split('DEST =')[0], g)
AUTH, B = g['AUTH'], g['B']

LI_POSTS = [244, 363, 365, 367, 369, 1786, 15587, 15615, 15633, 15664, 15757, 15890, 15932, 15979, 16007, 16131, 16217]
PASOS = {
    # paso: [(tipo, id, viejo, nuevo, veces)]
    'correo': [('posts', 15664, '<a href="Cratingexpress01@gmail.com">', '<a href="mailto:cratingexpress01@gmail.com">', 1)],
    'sitiodemo': [('pages', 1029, ' url="http://www.sitiodemo.com" url_new_window="on"', '', 1)],
    'logismarket': [
        ('pages', 54, 'https://www.logismarket.es/blog/normas-nimf-15-ispm-15-paises?srsltid=AfmBOooMZ6OiR3BOrh6luM6c6L8mr1QupK02ZWa0jEB-kyT8rK9t0sty', 'https://www.ippc.int/es/publications/640/', 1),
        ('pages', 54, 'https://www.logismarket.es/blog/normas-nimf-15-ispm-15-paises?srsltid=AfmBOorjur9I-9BJLRGW7ZCFoR1bW_KaKnnAOM4is86hNRVJwc7b6PbV', 'https://www.ippc.int/es/publications/640/', 1),
    ],
    'linkedin': [('posts', p, 'https://ru.linkedin.com/company/cratingexpres-crating-company', 'https://www.linkedin.com/company/cratingexpres-crating-company', 1) for p in LI_POSTS],
    # Tanda 7: errores de escritura en botones y títulos (el inglés va aparte, en TranslatePress).
    # Ojo: los botones con global_module="..." se muestran desde la Biblioteca de Divi (no la expone la API):
    # «Mas Servicios» (1609), «Cotización Gratis!.» (1610), la cinta «😃 Cotización Gratis!.» (sección 2144),
    # «Cotización Gratis!» (1730). Esos se editan en el panel; acá solo lo que es propio de cada página.
    # t7-gracias tocó la copia del módulo 1609 dentro de la página 1709: no se ve, pero queda igual a la biblioteca.
    't7-gracias': [('pages', 1709, 'button_text="Mas Servicios"', 'button_text="Más Servicios"', 1)],
    't7-portada': [
        ('pages', 39, 'button_text="Ver Mas Testimonios"', 'button_text="Ver Más Testimonios"', 1),
        ('pages', 39, 'button_text="¿Tu que opinas?.."', 'button_text="¿Tú qué opinas?"', 1),
    ],
    't7-cotizacion': [('pages', 50, '<b>😃 Cotización Gratis!..</b>', '<b>😃 ¡Cotización Gratis!</b>', 1)],
    # Tanda 8 (hallazgo 27): un solo título principal (H1) por página.
    # Portada: «Las ultimas opiniones…» pasa de H1 a H2, con tilde. Como H1 medía 46 px (más de 980 px de ancho)
    # y 22 px (980 o menos); el bloque fijaba sus H2 en 44 px en todos los tamaños, así que se le dan esos mismos tamaños.
    't8-portada-h1': [('pages', 39,
        'header_2_font_size="44px" text_orientation="center" custom_padding="|10px||10px" header_2_font_size_tablet="" header_2_font_size_phone="" header_2_font_size_last_edited="on|desktop" global_colors_info="{}"]<h1 style="text-align: center;"><span style="color: #ffffff;"><strong>Las ultimas opiniones acerca de nuestro servicio</strong></span></h1>',
        'header_2_font_size="46px" text_orientation="center" custom_padding="|10px||10px" header_2_font_size_tablet="22px" header_2_font_size_phone="22px" header_2_font_size_last_edited="on|phone" global_colors_info="{}"]<h2 style="text-align: center;"><span style="color: #ffffff;"><strong>Las últimas opiniones acerca de nuestro servicio</strong></span></h2>', 1)],
    # Entrada «how-much…»: el título ya lo pone el tema; se quita el mismo título repetido al principio del texto.
    't8-howmuch-h1': [('posts', 16824, '<h1>How Much Do Custom Crates Cost? Guía Completa y Actualizada</h1>\r\n', '', 1)],
}
COPIAS = {'tanda5': {('posts', p) for p in LI_POSTS} | {('pages', 1029), ('pages', 54)},
          'tanda7': {('pages', 1709), ('pages', 39), ('pages', 1029), ('pages', 56), ('pages', 50)},
          'tanda8': {('pages', 39), ('posts', 16824), ('pages', 56), ('pages', 16058), ('pages', 599)}}


def req(path, data=None):
    url = B + path + ('&' if '?' in path else '?') + 'nc=%d' % time.time()
    body = json.dumps(data).encode() if data is not None else None
    r = urllib.request.Request(url, data=body, method='POST' if data is not None else 'GET',
                               headers={'Authorization': AUTH, 'User-Agent': 'respaldo-local', 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=90))


def raw(tipo, i):
    return req(f'/wp/v2/{tipo}/{i}?context=edit')['content']['raw']


def main():
    accion = sys.argv[1]
    if accion == 'copia':
        tanda = sys.argv[2] if len(sys.argv) > 2 else 'tanda5'
        for tipo, i in sorted(COPIAS[tanda]):
            d = req(f'/wp/v2/{tipo}/{i}?context=edit')
            json.dump(d, open(f'{BK}/{tipo[:-1]}_{i}_antes_{tanda}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            print('copia', tipo, i, d['modified_gmt'], len(d['content']['raw']))
        return
    paso = sys.argv[2]
    ok = True
    por_item = {}
    for tipo, i, viejo, nuevo, veces in PASOS[paso]:
        por_item.setdefault((tipo, i), []).append((viejo, nuevo, veces))
    for (tipo, i), cambios in por_item.items():
        actual = raw(tipo, i)
        previsto = actual
        for viejo, nuevo, veces in cambios:
            n = previsto.count(viejo)
            if n != veces:
                print(f'FALLA {tipo} {i}: "{viejo[:60]}" aparece {n} veces (se esperaban {veces}); no se toca')
                ok = False
                break
            previsto = previsto.replace(viejo, nuevo)
        else:
            if accion == 'ver':
                print(f'OK   {tipo} {i}: {len(cambios)} cambio(s) listos')
                continue
            req(f'/wp/v2/{tipo}/{i}', {'content': previsto})
            guardado = raw(tipo, i)
            igual = guardado == previsto
            ok &= igual
            print(('OK   ' if igual else 'FALLA'), tipo, i, 'guardado = previsto' if igual else 'EL CONTENIDO GUARDADO NO ES EL PREVISTO')
    print('\nRESULTADO:', 'TODO BIEN' if ok else 'HAY FALLAS')


main()
