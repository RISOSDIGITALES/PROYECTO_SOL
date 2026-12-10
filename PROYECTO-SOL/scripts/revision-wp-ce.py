"""Revisión completa del sitio tras cada cambio: compara contra la copia de la mañana."""
import json, os, re, time, urllib.request, sys, html
R='C:/SOLANGE RESPALDOS/PROYECTO_SOL GIT RESPALDO'; BK=R+'/respaldos-wp-ce/2026-12-07_0808'
g={'__file__':R+'/PROYECTO-SOL/scripts/respaldo-wp-ce.py'}
exec(open(g['__file__'],encoding='utf-8').read().split('DEST =')[0], g); AUTH,B=g['AUTH'],g['B']
def api(p):
    return json.load(urllib.request.urlopen(urllib.request.Request(B+p+('&' if '?' in p else '?')+'nc=%d'%time.time(),headers={'Authorization':AUTH,'User-Agent':'respaldo-local'}),timeout=60))
def pub(u):
    return urllib.request.urlopen(urllib.request.Request(u+('&' if '?' in u else '?')+'v=%d'%time.time(),headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf-8','ignore')
ok=True
def chk(nombre, cond, extra=''):
    global ok; ok&=bool(cond); print(('OK   ' if cond else 'FALLA'), nombre, extra)
copia={x['id']:x for x in json.load(open(BK+'/cf7_formularios.json',encoding='utf-8'))}
desp=json.load(open(BK+'/cf7_15397_despues_tanda1.json',encoding='utf-8'))
previsto=open(BK+'/cf7_15397_tanda7_previsto.txt',encoding='utf-8',newline='').read()
ESP_EN=sys.argv[1] if len(sys.argv)>1 else 'Choose an option'
f=api('/contact-form-7/v1/contact-forms/15397'); P=f['properties']
chk('formulario cotización = texto previsto (tanda 4: tildes, Foam, Gobierno)', P['form']['content'].replace(chr(13),'')==previsto.replace(chr(13),''))
chk('campos del formulario iguales a la tanda 1 (mismos nombres)', [x['name'] for x in P['form']['fields']]==[x['name'] for x in desp['properties']['form']['fields']])
for k in ('mail','mail_2','additional_settings'): chk(f'cotización: {k} igual a la copia', P[k]==copia[15397]['properties'][k])
# Tanda 4: los mensajes pasaron al español (su inglés está en TranslatePress); el resto, igual a la copia.
_msj = dict(copia[15397]['properties']['messages']); _msj.update({k: v[0] for k, v in json.load(open(BK+'/cf7_15397_tanda4_mensajes.json', encoding='utf-8')).items()})
chk('cotización: mensajes = los previstos en español (tanda 4)', P['messages'] == _msj)
z=P['ctz_zapier']; zc=copia[15397]['properties']['ctz_zapier']
chk('envío a n8n activo y con la misma dirección/método/correo', all(z.get(k)==zc[k] for k in zc), json.dumps({k:z.get(k) for k in ('activate','send_mail','custom_method')}))
chk('formulario Contáctenos intacto', api('/contact-form-7/v1/contact-forms/15393')['properties']==copia[15393]['properties'])
pages_now={p['id']:p['modified_gmt'] for p in api('/wp/v2/pages?per_page=100&context=edit&status=any')}
pages_bk={p['id']:p['modified_gmt'] for p in json.load(open(BK+'/tipo_page.json',encoding='utf-8'))}
# Reemplazos exactos de las tandas 8 y 9 (los mismos que aplicó enlaces-wp-ce.py).
_e8 = {}
exec(open(R + '/PROYECTO-SOL/scripts/enlaces-wp-ce.py', encoding='utf-8').read().split('\ndef req')[0], _e8)
_T9 = {}
for _ps, _lst in _e8['PASOS'].items():
    if _ps.startswith('t9-'):
        for _tp, _ii, _v, _n, _k in _lst: _T9.setdefault(_ii, []).append((_v, _n))
def _sin_t9(i, c):  # deshace en el contenido actual los textos de imágenes de la tanda 9
    for _v, _n in _T9.get(i, []): c = c.replace(_n, _v, 1)
    return c
_T10 = {}  # tanda 10: (tipo en plural, id) -> [(enlace viejo, enlace directo)]
for _ps, _lst in _e8['PASOS'].items():
    if _ps.startswith(('t10-', 't14-', 't15-')):  # t14: sin el «.» del carrusel; t15: WhatsApp de Marco en cotización
        for _tp, _ii, _v, _n, _k in _lst: _T10.setdefault((_tp, _ii), []).append((_v, _n))
def _con_t10(tipo, i, c):  # aplica a una copia vieja los enlaces directos de la tanda 10 (tipo: page/pages/post/posts)
    for _v, _n in _T10.get((tipo if tipo.endswith('s') else tipo + 's', i), []): c = c.replace(_v, _n)
    return c
# Tanda 10: cada página/entrada = su copia previa con solo los enlaces cambiados.
for (_tp, _ii), _cs in _T10.items():
    if not os.path.exists(f'{BK}/{_tp[:-1]}_{_ii}_antes_tanda10.json'): continue  # p. ej. página 50: solo tanda 15
    _prev = _con_t10(_tp, _ii, json.load(open(f'{BK}/{_tp[:-1]}_{_ii}_antes_tanda10.json', encoding='utf-8'))['content']['raw'])
    chk(f'tanda 10: {_tp[:-1]} {_ii} = copia previa con solo los enlaces directos', api(f'/wp/v2/{_tp}/{_ii}?context=edit')['content']['raw'] == _prev)
# Tanda 9: cada página = su copia previa con solo los textos de imágenes agregados.
for _ii, _cs in _T9.items():
    _prev = json.load(open(f'{BK}/page_{_ii}_antes_tanda9.json', encoding='utf-8'))['content']['raw']
    for _v, _n in _cs: _prev = _prev.replace(_v, _n, 1)
    chk(f'tanda 9: página {_ii} = copia previa con solo {len(_cs)} texto(s) de imagen agregados', api(f'/wp/v2/pages/{_ii}?context=edit')['content']['raw'] == _con_t10('pages', _ii, _prev))
# Tanda 3: Contáctenos (875) y Preguntas frecuentes (54) cambiaron a propósito (enlace tel:); el resto, intacto.
A_PROPOSITO = {875, 54, 1029, 16120, 39, 50, 1709, 599, 46, 48, 16058}  # 1029 (Testimonios): tanda 5, sin enlace a sitiodemo; 16120: tanda 6, guardada sin cambios para el noindex; 39, 50, 1709: tanda 7 (textos de botones y título); 599, 46: tanda 9 (textos de imágenes); 48, 16058: tanda 10 (enlaces directos)
_p16120 = api('/wp/v2/pages/16120?context=edit')
chk('página 16120: sigue vacía y con el mismo título', _p16120['content']['raw'] == '' and _p16120['title']['raw'] == 'Cajones y Refuerzos' and _p16120['status'] == 'publish')
chk('ninguna otra página modificada', {i: v for i, v in pages_now.items() if i not in A_PROPOSITO} == {i: v for i, v in pages_bk.items() if i not in A_PROPOSITO}, str([i for i in pages_now if pages_now[i] != pages_bk.get(i) and i not in A_PROPOSITO]))
for pid, previsto_p in ((875, '[et_pb_blurb title="+1 (786) 558-6007" url="tel:+17865586007" '), (54, '<a href="tel:+17865586007">+1 (786) 558-6007</a></b>')):
    _c = _sin_t9(pid, api(f'/wp/v2/pages/{pid}?context=edit')['content']['raw'])
    _b = _con_t10('pages', pid, [p for p in json.load(open(BK + '/tipo_page.json', encoding='utf-8')) if p['id'] == pid][0]['content']['raw'])
    _sin = _c.replace('url="tel:+17865586007" ', '', 1) if pid == 875 else _c.replace('<a href="tel:+17865586007">+1 (786) 558-6007</a>', '+1 (786) 558-6007', 1)
    if pid == 54:  # tanda 5: los 2 enlaces de logismarket (artículo que ya no existe) van a la norma oficial
        for _v in ('https://www.logismarket.es/blog/normas-nimf-15-ispm-15-paises?srsltid=AfmBOooMZ6OiR3BOrh6luM6c6L8mr1QupK02ZWa0jEB-kyT8rK9t0sty', 'https://www.logismarket.es/blog/normas-nimf-15-ispm-15-paises?srsltid=AfmBOorjur9I-9BJLRGW7ZCFoR1bW_KaKnnAOM4is86hNRVJwc7b6PbV'):
            _sin = _sin.replace('https://www.ippc.int/es/publications/640/', _v, 1)
    chk(f'página {pid}: solo cambió el enlace tel: (todo lo demás igual a la copia)', previsto_p in _c and _sin == _b)
for lang, u in (('ES', 'https://cratingexpress.com/contactenos/'), ('EN', 'https://cratingexpress.com/en/contactenos/'), ('ES', 'https://cratingexpress.com/preguntas-mas-frecuentes/'), ('EN', 'https://cratingexpress.com/en/preguntas-mas-frecuentes/')):
    _h = pub(u)
    chk(f'{lang}: {u.split(".com/")[1]} tiene el enlace tel: y el pie también', _h.count('href="tel:+17865586007"') >= 2 and 'id="footer-info"' in _h)
_pie_es = re.search(r'<div id="footer-info">(.*?)</div>', pub('https://cratingexpress.com/'), re.S).group(1)
_pie_en = re.search(r'<div id="footer-info">(.*?)</div>', pub('https://cratingexpress.com/en/'), re.S).group(1)
chk('pie ES con enlace y en español', 'Diseñado por' in _pie_es and 'href="tel:+17865586007"' in _pie_es)
chk('pie EN con enlace y en inglés', 'Designed by' in _pie_en and 'Diseñado' not in _pie_en and 'href="tel:+17865586007"' in _pie_en)
# Tanda 5: enlaces malos. Cada página/entrada tocada = su copia previa con solo el enlace cambiado; ninguna otra entrada cambió.
_t5 = {'page': {1029: [(' url="http://www.sitiodemo.com" url_new_window="on"', '')]}, 'post': {15664: [('<a href="Cratingexpress01@gmail.com">', '<a href="mailto:cratingexpress01@gmail.com">')]}}
_LI = [244, 363, 365, 367, 369, 1786, 15587, 15615, 15633, 15664, 15757, 15890, 15932, 15979, 16007, 16131, 16217]
for _p in _LI: _t5['post'].setdefault(_p, []).append(('https://ru.linkedin.com/company/cratingexpres-crating-company', 'https://www.linkedin.com/company/cratingexpres-crating-company'))
for _tipo, _items in _t5.items():
    for _i, _cs in _items.items():
        _prev = json.load(open(f'{BK}/{_tipo}_{_i}_antes_tanda5.json', encoding='utf-8'))['content']['raw']
        for _a, _b2 in _cs: _prev = _prev.replace(_a, _b2)
        _prev = _con_t10(_tipo, _i, _prev)
        _act = api(f'/wp/v2/{_tipo}s/{_i}?context=edit')['content']['raw']
        chk(f'tanda 5: {_tipo} {_i} = copia previa con solo el enlace corregido', (_sin_t9(_i, _act) if _tipo == 'page' else _act) == _prev)
_posts_now = {p['id']: p['modified_gmt'] for p in api('/wp/v2/posts?per_page=100&context=edit&status=any')}
_posts_bk = {p['id']: p['modified_gmt'] for p in json.load(open(BK + '/tipo_post.json', encoding='utf-8'))}
_post_a_proposito = set(_t5['post']) | {16824} | {_ii for _tp, _ii in _T10 if _tp == 'posts'}  # 16824: tanda 8, sin el título repetido; tanda 10: enlaces directos
chk('ninguna otra entrada del blog modificada', {i: v for i, v in _posts_now.items() if i not in _post_a_proposito} == {i: v for i, v in _posts_bk.items() if i not in _post_a_proposito})
for _u in ('ispm-15-para-embalajes-de-madera/', 'en/ispm-15-para-embalajes-de-madera/', 'testimonios/', 'en/testimonios/', 'preguntas-mas-frecuentes/', 'en/preguntas-mas-frecuentes/', 'cunas-de-madera/', 'en/cunas-de-madera/'):
    _h = pub('https://cratingexpress.com/' + _u)
    chk(f'tanda 5 público: {_u} sin enlaces malos', not any(k in _h for k in ('ru.linkedin.com', 'sitiodemo', 'logismarket', 'href="Cratingexpress01')))
# Tanda 6: títulos de Google sin emojis (Rank Math). La descripción de cada página sigue igual.
_t6 = {'blog/': ('Blog - Noticias, Tips y Buenas Prácticas de Embalaje de Madera', 'Blog para actualizarte sobre embalajes de madera.'),
       'cotizacion-gratis/': ('Cotización Gratis - Crating Express', 'Cotización gratis ahora. Completa nuestro formulario')}
for _u, (_tit, _desc) in _t6.items():
    for _l in ('', 'en/'):
        _h = pub('https://cratingexpress.com/' + _l + _u)
        _tt = re.search(r'<title>([^<]*)</title>', _h)
        chk(f'tanda 6: título de /{_l}{_u} sin emoji', bool(_tt) and _tt.group(1) == _tit and f'og:title" content="{_tit}"' in _h and _desc in _h, _tt.group(1) if _tt else 'sin título')
# Tanda 6: /cajones-y-refuerzos/ (página 16120, vacía) fuera de Google con noindex; el resto de las páginas, indexables.
for _l in ('', 'en/'):
    _h = pub('https://cratingexpress.com/' + _l + 'cajones-y-refuerzos/')
    chk(f'tanda 6: /{_l}cajones-y-refuerzos/ con noindex', '<meta name="robots" content="follow, noindex"/>' in _h)
for _u in ('', 'blog/', 'cotizacion-gratis/', 'crating-express/', 'preguntas-mas-frecuentes/'):
    chk(f'tanda 6: /{_u} sigue indexable', 'content="follow, index' in pub('https://cratingexpress.com/' + _u))
# Tanda 7: errores de escritura en botones. Páginas = copia previa con solo esos textos; los botones globales
# (Biblioteca de Divi 1609, 1610, 1730, 2144) no se leen por la API: se comprueban en las páginas públicas.
_t7 = {39: [('button_text="Ver Mas Testimonios"', 'button_text="Ver Más Testimonios"'), ('button_text="¿Tu que opinas?.."', 'button_text="¿Tú qué opinas?"')],
       50: [('<b>😃 Cotización Gratis!..</b>', '<b>😃 ¡Cotización Gratis!</b>')],
       1709: [('button_text="Mas Servicios"', 'button_text="Más Servicios"')]}
# Tanda 8 (hallazgo 27): los reemplazos exactos salen de enlaces-wp-ce.py (mismo texto que se aplicó).
_t7[39] += [(_v, _n) for _tp, _ii, _v, _n, _k in _e8['PASOS']['t8-portada-h1']]
for _tp, _ii, _v, _n, _k in _e8['PASOS']['t8-howmuch-h1']:
    _prev = _con_t10('posts', _ii, json.load(open(f'{BK}/post_{_ii}_antes_tanda8.json', encoding='utf-8'))['content']['raw'].replace(_v, _n, 1))
    chk(f'tanda 8: entrada {_ii} = copia previa sin el título repetido', api(f'/wp/v2/posts/{_ii}?context=edit')['content']['raw'] == _prev)
for _u, _n1 in (('', 'Cajones de madera a la medida y Embalaje industrial en Miami'), ('en/', 'Custom-made wooden crates and Industrial Packaging in Miami'),  # tanda 11: «drawers» → «crates»
                ('how-much-do-custom-crates-cost/', 'How Much Do Custom Crates Cost? Guía Completa y Actualizada'),
                ('en/how-much-do-custom-crates-cost/', 'How Much Do Custom Crates Cost? A Complete, Up-to-Date Guide')):  # tanda 16: título en inglés
    _hs = [html.unescape(re.sub(r'<[^>]+>', '', _x)).strip() for _x in re.findall(r'<h1\b[^>]*>(.*?)</h1>', pub('https://cratingexpress.com/' + _u), re.S)]
    chk(f'tanda 8: un solo título principal en /{_u}', _hs == [_n1], str(_hs))
for _l, _t in (('', 'Las últimas opiniones acerca de nuestro servicio'), ('en/', 'The latest opinions about our service')):
    chk(f'tanda 8: subtítulo de opiniones en /{_l}', f'<h2 style="text-align: center;"><span style="color: #ffffff;"><strong>{_t}</strong></span></h2>' in pub('https://cratingexpress.com/' + _l))
for _i, _cambios in _t7.items():
    _prev = json.load(open(f'{BK}/page_{_i}_antes_tanda7.json', encoding='utf-8'))['content']['raw']
    for _v, _n in _cambios:
        _prev = _prev.replace(_v, _n, 1)
    _prev = _con_t10('pages', _i, _prev)
    chk(f'tanda 7: página {_i} = copia previa con solo los textos corregidos', _sin_t9(_i, api(f'/wp/v2/pages/{_i}?context=edit')['content']['raw']) == _prev)
_btn = lambda h: [html.unescape(m.strip()) for m in re.findall(r'<a[^>]*class="[^"]*et_pb_(?:button|promo_button)[^"]*"[^>]*>(.*?)</a>', h, re.S)]
_t7pub = {'': (['¡Cotización Gratis!', 'Más Servicios', '¡Cotización Gratis!', 'Ver Más Testimonios', '¿Tú qué opinas?', '😃 ¡Cotización Gratis!'],
               ['Free Quote!', 'More Services', 'Free Quote!', 'See More Testimonials', 'What do you think?', '😃 Free Quote!']),
          'testimonios/': (['¡Cotización Gratis!'], ['Free Quote!']),
          'blog/': (['¡Cotización Gratis!', '😃 ¡Cotización Gratis!'], ['Free Quote!', '😃 Free Quote!']),
          'agradecimiento-por-enviar-cotizacion/': (['Más Servicios'], ['More Services'])}
for _u, (_es, _en) in _t7pub.items():
    chk(f'tanda 7 ES: botones de /{_u}', _btn(pub('https://cratingexpress.com/' + _u)) == _es)
    chk(f'tanda 7 EN: botones de /en/{_u}', _btn(pub('https://cratingexpress.com/en/' + _u)) == _en)
for _l, _t in (('', '😃 ¡Cotización Gratis!'), ('en/', '😃 Free Quote!')):
    chk(f'tanda 7: título de /{_l}cotizacion-gratis/', f'<b>{_t}</b></h1>' in pub('https://cratingexpress.com/' + _l + 'cotizacion-gratis/'))
# Tanda 9: ninguna imagen sin texto alternativo en las páginas tocadas (ES y EN; la de Privacidad es una imagen rota, aparte).
for _u in ('', 'contactenos/', 'terminos-y-condiciones/', 'cotizacion-gratis/', 'madera-tratada-ispm-15/', 'testimonios/',
           'how-much-do-custom-crates-cost/', 'embalajes-madera-miami-obras-arte/', 'embalaje-militar-madera-ht-ispm-15/'):
    for _l in ('', 'en/'):
        _sin_alt = [t for t in re.findall(r'<img\b[^>]*>', pub('https://cratingexpress.com/' + _l + _u)) if not re.search(r'\balt="[^"]+"', t)]
        chk(f'tanda 9: /{_l}{_u} sin imágenes sin texto', not _sin_alt, str(_sin_alt)[:200])
# Tanda 11: «Términos» con tilde en el título y la descripción para Google (Rank Math), ES y EN.
for _l in ('', 'en/'):
    _h = pub('https://cratingexpress.com/' + _l + 'terminos-y-condiciones/')
    chk(f'tanda 11: título de /{_l}terminos-y-condiciones/ con tilde', '<title>Términos y condiciones - Crating Express</title>' in _h
        and 'content="Términos y condiciones de Crating Express para la elaboración de sus embalajes de madera para exportación."' in _h and 'Terminos y condiciones -' not in _h)
# Tanda 10: ninguna página pública (ES ni EN) enlaza a las direcciones viejas que redirigían o daban 404 en inglés.
_viejos = ('ispm15-para-embalajes-de-madera', 'jaulas-de-madera-para-embalaje', 'galeria-de-servicios', 'cajas-de-embalaje-al-por-mayor', 'cratingexpress.com/contact"', 'cratingexpress.com/en/contact"')
for _u in ('', 'cajas-de-madera-embalaje/', 'tipos-de-embalaje-de-madera/', 'preguntas-mas-frecuentes/', 'how-much-do-custom-crates-cost/',
           'cajones-madera-medida-miami-descuento/', 'mejores-precios-en-embalajes-de-madera-en-miami/', 'nuevo-blog-cratingexpress-embalaje-madera/'):
    for _l in ('', 'en/'):
        _h = pub('https://cratingexpress.com/' + _l + _u)
        chk(f'tanda 10: /{_l}{_u} sin enlaces a direcciones viejas', not [k for k in _viejos if k in _h], str([k for k in _viejos if k in _h]))
_m9 = {}
exec(open(R + '/PROYECTO-SOL/scripts/alt-media-wp-ce.py', encoding='utf-8').read().split('\ndef req')[0], _m9)
_mbk = json.load(open(_m9['COPIA'], encoding='utf-8'))
for _id, (_es, _en) in _m9['ALT'].items():
    _f = api(f'/wp/v2/media/{_id}?context=edit')
    _dif = [k for k in _f if k not in ('alt_text', 'modified', 'modified_gmt', '_links', 'description', 'slug', 'link') and _f[k] != _mbk[str(_id)].get(k)]
    chk(f'tanda 9: imagen {_id} de la biblioteca con su texto y nada más cambiado', _f['alt_text'] == _es and not _dif and _f['description']['raw'] == _mbk[str(_id)]['description']['raw'], str(_dif))
# Tanda 8: título de la ventana de salida (módulo global 2144 de la Biblioteca de Divi).
for _l, _t, _no in (('', '¡Espera!', 'Espera!.'), ('en/', 'Wait!', 'Waiting!.')):
    _h = pub('https://cratingexpress.com/' + _l)
    chk(f'tanda 8: ventana de salida de /{_l}', f'<span>{_t}</span></h4>' in _h and _no not in _h)
plug_now=sorted((p['plugin'],p['status'],p['version']) for p in api('/wp/v2/plugins'))
plug_bk=sorted((p['plugin'],p['status'],p['version']) for p in json.load(open(BK+'/complementos.json',encoding='utf-8')))
_ACT = {'translatepress-multilingual/index': '3.4.2'}  # actualizaciones automáticas ya vistas (TranslatePress, 9-dic)
plug_bk = sorted((pl, st, _ACT.get(pl, v)) for pl, st, v in plug_bk)
chk('complementos iguales (estado y versión)', plug_now==plug_bk, str(set(plug_now) ^ set(plug_bk)))
for lang,u in (('ES','https://cratingexpress.com/cotizacion-gratis/'),('EN','https://cratingexpress.com/en/cotizacion-gratis/')):
    h=pub(u); fm=h[h.find('wpcf7-f15397'):]
    tel=re.search(r'<input[^>]*name="telefono"[^>]*>',fm).group(0); fe=re.search(r'<input[^>]*name="Fecha"[^>]*>',fm).group(0)
    vac=re.findall(r'<option value=""[^>]*>([^<]*)</option>',fm)
    esperado=ESP_EN if lang=='EN' else 'Elija una opción'
    vals=re.findall(r'<option value="([^"]+)"',fm)
    chk(f'{lang}: teléfono obligatorio', 'aria-required="true"' in tel)
    chk(f'{lang}: fecha sin días pasados', 'min="' in fe)
    chk(f'{lang}: opción vacía en su idioma', len(vac)==2 and all(esperado in v for v in vac), str(vac))
    chk(f'{lang}: valores que recibe el CRM siguen en español', 'Cajones Cerrados' in vals and 'Gobierno' in vals and 'Cajas y Carpintería de Madera al por Mayor' in vals and 'Comercial' in vals)
    chk(f'{lang}: sin nota de Internet Explorer', 'xplorer' not in fm)
    # Tanda 4: textos corregidos; en EN, nada del formulario debe quedar en español.
    _txt = re.sub(r'<[^>]+>', '|', fm)
    if lang == 'ES':
        chk('ES: textos corregidos (tildes, Foam, Gobierno)', all(k in _txt for k in ('Correo Electrónico:', 'Teléfono:', 'Cajas y Carpintería', 'Gobierno',
            '¿Requieres protección adicional con cartón, plástico de burbujas, papel de embalaje, papel antiadherente, foam, etc.? Por favor, especifica.')) and not any(k in _txt for k in ('Electronico', 'Telefono', 'Foem', 'Gubierno', 'Cajas Y ', 'etc? ,')))  # tanda 7: frase de protección
    else:
        chk('EN: formulario en inglés (sin textos en español)', all(k in _txt for k in ('Email:', 'Phone:', 'Closed Crates', 'Wholesale Wood Boxes and Carpentry', 'Government', 'Length', 'Width', 'Height', 'foam, etc.? Please specify.')) and not any(k in _txt for k in ('Correo', 'Teléfono', 'Gobierno', 'Requieres', 'Cajas y', 'Closed Drawers')))
    chk(f'{lang}: página responde y trae el formulario', 'wpcf7-f15397' in h and ('Enviar Cotización' in fm if lang=='ES' else 'Send Quote' in fm))
# Tanda 2 (CSS del celular): el archivo de Divi que cargan todas las páginas trae lo de siempre + el bloque del formulario.
_cssurl = re.findall(r'https://cratingexpress\.com/wp-content/et-cache/global/et-divi-customizer-global\.min\.css\?ver=\d+', pub('https://cratingexpress.com/cotizacion-gratis/'))
_css = pub(_cssurl[0]) if _cssurl else ''
chk('CSS: lo que ya tenía el sitio sigue (formularios, menú)', all(k in _css for k in ('formulario-responsivo', 'boton-resaltado', 'menu-cta', 'wpcf7-submit:hover', 'et-fixed-header')))
chk('CSS: bloque del formulario en el celular (tabla y botones)', '@media (max-width:767px){div[id^="wpcf7-f15397-"]' in _css and all(k in _css for k in ('wpcf7-f15397-"] table{width:100%', 'wpcf7-f15397-"] .wpcf7-submit', 'wpcf7-f15397-"] .wpcf7-file')))
_p50 = _con_t10('pages', 50, json.load(open(f'{BK}/page_50_antes_tanda15.json', encoding='utf-8'))['content']['raw'])
chk('tanda 15: página 50 = copia previa con solo el aviso de WhatsApp', api('/wp/v2/pages/50?context=edit')['content']['raw'] == _p50)
for _l, _t in (('', 'Escríbele a Marco al +1 (786) 788-0417'), ('en/', 'Message Marco at +1 (786) 788-0417')):
    _h = pub('https://cratingexpress.com/' + _l + 'cotizacion-gratis/')
    chk(f'tanda 15: aviso de WhatsApp en /{_l}cotizacion-gratis/', f'<a href="https://wa.me/17867880417" target="_blank" rel="noopener">{_t}</a>' in _h)
for _l in ('', 'en/', 'testimonios/', 'en/blog/'):
    _f = pub('https://cratingexpress.com/' + _l); _f = _f[_f.find('id="footer-info"'):][:700]
    chk(f'tanda 15: WhatsApp de Marco en el pie de /{_l}', 'WhatsApp: <a href="https://wa.me/17867880417"' in _f and 'href="tel:+17865586007"' in _f)
chk('CSS tanda 13: títulos de la portada en el celular', '.home .et_pb_text_0 h2,.home .et_pb_text_1 h2{font-size:32px!important' in _css)
chk('CSS tanda 14: espacio bajo el banner en el celular', '.home .et_pb_fullwidth_slider_0{margin-bottom:20px!important' in _css)
chk('CSS tanda 14: menú en una línea a 981-1279 px, solo español', 'body.translatepress-es_ES #top-menu>li>a{font-size:15px!important' in _css)
for _l in ('', 'en/'):
    chk(f'tanda 14: sin el título «.» en el carrusel de /{_l}', '<h2 class="et_pb_slide_title">.</h2>' not in pub('https://cratingexpress.com/' + _l))
print('\nRESULTADO:', 'TODO BIEN' if ok else 'HAY FALLAS')
