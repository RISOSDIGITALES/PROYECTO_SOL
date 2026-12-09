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
    # Tanda 9 (hallazgo 29): texto alternativo de imágenes puestas dentro de las páginas (Divi no usa el de la biblioteca).
    # TranslatePress no traduce los textos de imágenes en este sitio (ningún alt existente sale en inglés): quedan en español.
}
_U = 'https://cratingexpress.com/wp-content/uploads/'
for _paso, _tipo, _id, _attr, _archivo, _alt in [
        ('t9-portada', 'pages', 39, 'image', '2018/12/puntualidad-en-crating-express-1.gif', 'Icono de cronómetro: puntualidad'),
        ('t9-portada', 'pages', 39, 'image', '2018/12/ahorrar-en-cajas-de-embalaje.png', 'Icono de alcancía: ahorro en cajas de embalaje'),
        ('t9-portada', 'pages', 39, 'image', '2018/12/cajas-de-embalaje-a-la-medida.png', 'Icono de cinta métrica y plano: cajas a la medida'),
        ('t9-contacto', 'pages', 875, 'image', '2018/12/email-cratingexpress.png', 'Icono de correo electrónico'),
        ('t9-terminos', 'pages', 599, 'src', '2019/11/Crating-company-Cotizacion-gratis-para-ti.jpg', 'Carpintero de Crating Express con una tabla de madera'),
        ('t9-cotizacion', 'pages', 50, 'src', '2019/01/Precios-bajos-de-embalae-de-madera.jpg', 'Embalajes y carpintería con madera: servicio a tiempo y precios bajos'),
        ('t9-madera-tratada', 'pages', 46, 'src', '2018/10/certificado3.png', 'Sello de madera tratada HT según la norma ISPM-15'),
        ('t9-madera-tratada', 'pages', 46, 'src', '2018/10/certificado2.png', 'Sello Export Certified HT ISPM 15 de Crating Express')]:
    PASOS.setdefault(_paso, []).append((_tipo, _id, f'{_attr}="{_U}{_archivo}"', f'{_attr}="{_U}{_archivo}" alt="{_alt}"', 1))
for _archivo, _alt in [('meojres-votos-300x63.png', 'Calificación de 5 estrellas'), ('logos-de-empres.jpg', 'Cliente de Crating Express'),
                       ('logos-de-empres0.jpg', 'Vector Management Group'), ('logos-de-empres1.jpg', 'GAP Forwarding Inc.'),
                       ('logos-de-empres2.jpg', 'Cargo Management Group'), ('logos-de-empres3.jpg', 'Equipsa, Inc.'),
                       ('logos-de-empres4.jpg', 'Miami Digital, Inc.'), ('logos-de-empres5.jpg', 'Crowley'),
                       ('logos-de-empres6.jpg', 'Global Cargo'), ('logos-de-empres7.jpg', 'Interworld Freight'),
                       ('logos-de-empres8.jpg', 'ADCOM Worldwide'), ('logos-de-empres9.jpg', 'Facey Consumer'),
                       ('bg_head_top_logo.jpg', 'IFS'), ('logos-de-empres212.jpg', 'Oxycargo Corporation')]:
    PASOS.setdefault('t9-testimonios', []).append(('pages', 1029, f'/2018/12/{_archivo}" alt=""', f'/2018/12/{_archivo}" alt="{_alt}"', 1))
# Tanda 10 (hallazgo 26): enlaces internos que pasaban por una redirección van directo al mismo destino de hoy.
# En inglés, 3 de las direcciones viejas daban 404 (la redirección solo existe en español): con esto también se arreglan.
_C = 'https://cratingexpress.com/'
_ISPM = (_C + 'ispm15-para-embalajes-de-madera/', _C + 'ispm-15-para-embalajes-de-madera/')
_JAULAS = (_C + 'jaulas-de-madera-para-embalaje/', _C + 'jaulas-de-madera-embarques-internacionales/')
PASOS.update({
    't10-ispm': [('posts', _p, *_ISPM, 2 if _p in (15932, 16217) else 1)
                 for _p in (15587, 244, 365, 15615, 15633, 15757, 15890, 15932, 15979, 16029, 16217)],
    't10-portada': [('pages', 39, *_JAULAS, 2)],
    't10-servicios': [('pages', 48, *_JAULAS, 1)],
    't10-galeria': [('pages', 16058, *_JAULAS, 1),
                    ('pages', 16058, _C + 'cajas-de-embalaje-al-por-mayor/', _C + 'cajones-madera-medida-miami-descuento/', 1)],
    't10-faq': [('pages', 54, _C + 'galeria-de-servicios/', _C + 'cajas-de-madera-embalaje/', 3)],
    't10-howmuch': [('posts', 16824, 'href="' + _C + 'contact"', 'href="' + _C + 'contactenos/"', 1)],
    # Tanda 14: el primer slide del carrusel de la portada tenia como titulo solo "." (hallazgo 34)
    't14-slide': [('pages', 39, '[et_pb_slide heading="." ', '[et_pb_slide ', 1)],
    # Tanda 15: WhatsApp de Marco arriba del formulario de cotizacion (pedido de la usuaria, 9-dic)
    't15-cotizacion': [('pages', 50, '<h1 style="text-align: center;"><b>😃 ¡Cotización Gratis!</b></h1>\r[/et_pb_text]',
                        '<h1 style="text-align: center;"><b>😃 ¡Cotización Gratis!</b></h1>\r\n<p style="text-align: center;">¿Prefieres cotizar por WhatsApp? <a href="https://wa.me/17867880417" target="_blank" rel="noopener">Escríbele a Marco al +1 (786) 788-0417</a></p>\r[/et_pb_text]', 1)],
})
COPIAS = {'tanda5': {('posts', p) for p in LI_POSTS} | {('pages', 1029), ('pages', 54)},
          'tanda7': {('pages', 1709), ('pages', 39), ('pages', 1029), ('pages', 56), ('pages', 50)},
          'tanda8': {('pages', 39), ('posts', 16824), ('pages', 56), ('pages', 16058), ('pages', 599)},
          'tanda9': {('pages', 39), ('pages', 875), ('pages', 599), ('pages', 50), ('pages', 46), ('pages', 1029)},
          'tanda10': {('posts', _p) for _p in (15587, 244, 365, 15615, 15633, 15757, 15890, 15932, 15979, 16029, 16217, 16824)}
                     | {('pages', _p) for _p in (39, 48, 16058, 54)},
          'tanda14': {('pages', 39)},
          'tanda15': {('pages', 50)}}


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
