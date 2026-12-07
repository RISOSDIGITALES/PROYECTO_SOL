"""Compara el texto visible de páginas públicas del sitio de CE contra la copia del 7-dic.
Sirve para confirmar, después de cada cambio, que no cambió ningún texto que no se quería cambiar
(por ejemplo, que una traducción al inglés no volvió al español).
Uso: python comparar-texto-wp-ce.py contactenos en/contactenos ...   (rutas sin dominio; vacío = portada)"""
import sys, re, os, time, html, difflib, urllib.request
COPIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'respaldos-wp-ce', '2026-12-07_0808', 'html-publico')

def texto(h):
    h = re.sub(r'(?is)<(script|style|noscript|template)\b.*?</\1>', ' ', h)
    h = re.sub(r'(?is)<head\b.*?</head>', ' ', h)
    h = re.sub(r'(?s)<[^>]+>', '\n', h)
    lineas = [re.sub(r'\s+', ' ', html.unescape(x)).strip() for x in h.split('\n')]
    # Fuera: la suma anti-spam del formulario de Contáctenos ("14 + 8"), que cambia en cada carga.
    return [x for x in lineas if x and not re.fullmatch(r'\d{1,2} \+ \d{1,2}', x)]

def archivo(ruta):
    n = 'cratingexpress_com' + ('_' + re.sub(r'[^a-z0-9]+', '_', ruta.strip('/').lower()) if ruta.strip('/') else '')
    return os.path.join(COPIA, n + '.html')

rutas = sys.argv[1:] or ['']
if rutas == ['todas']:  # las 64 páginas de la copia (ES y EN)
    import glob
    rutas = []
    for f in sorted(glob.glob(os.path.join(COPIA, '*.html'))):
        m = re.search(r'<link rel="canonical" href="https://cratingexpress\.com/([^"]*)"', open(f, encoding='utf-8', errors='ignore').read())
        if m: rutas.append(m.group(1))
todo_igual = True
for ruta in rutas:
    u = 'https://cratingexpress.com/' + (ruta.strip('/') + '/' if ruta.strip('/') else '')
    vivo = urllib.request.urlopen(urllib.request.Request(u + '?v=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'ignore')
    antes = open(archivo(ruta), encoding='utf-8', errors='ignore').read()
    a, b = texto(antes), texto(vivo)
    dif = [d for d in difflib.unified_diff(a, b, lineterm='', n=0) if d[:1] in '+-' and d[:3] not in ('+++', '---')]
    print(('IGUAL ' if not dif else 'CAMBIA') + '  ' + u)
    for d in dif[:30]: print('        ' + d[:160])
    todo_igual &= not dif
print('\nRESULTADO:', 'TEXTO IGUAL A LA COPIA' if todo_igual else 'HAY TEXTOS DISTINTOS (revisar arriba)')
