"""Copia de solo lectura del WordPress de Crating Express por la API REST.
El usuario sale de la variable de Windows WP_CE_USUARIO (no es secreto; así el candado no frena
CLAUDE.md, decidido el 7-dic). La contraseña de aplicación, de .secrets.local.md (WP_CE_APP_PASSWORD).
En otra computadora: [Environment]::SetEnvironmentVariable("WP_CE_USUARIO", "<usuario>", "User")
Guarda todo en respaldos-wp-ce/<fecha-hora>/ (fuera de git). No escribe nada en el sitio."""
import base64, json, os, sys, time, urllib.request, urllib.error, urllib.parse
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sec = {}
for l in open(os.path.join(RAIZ, '.secrets.local.md'), encoding='utf-8'):
    if '=' in l and not l.startswith('#'):
        k, v = l.rstrip('\r\n').split('=', 1); sec[k.strip()] = v.strip()
def _usuario():
    u = os.environ.get('WP_CE_USUARIO')
    if not u and os.name == 'nt':
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as k:
                u = winreg.QueryValueEx(k, 'WP_CE_USUARIO')[0]
        except OSError:
            pass
    if not u:
        sys.exit('Falta la variable de Windows WP_CE_USUARIO (ver el comentario del principio).')
    return u
AUTH = 'Basic ' + base64.b64encode(f"{_usuario()}:{sec['WP_CE_APP_PASSWORD']}".encode()).decode()
B = 'https://cratingexpress.com/wp-json'
DEST = os.path.join(RAIZ, 'respaldos-wp-ce', time.strftime('%Y-%m-%d_%H%M'))
os.makedirs(DEST, exist_ok=True)
resumen = {}

def get(url):
    r = urllib.request.Request(url, headers={'Authorization': AUTH, 'User-Agent': 'respaldo-local'})
    with urllib.request.urlopen(r, timeout=60) as resp:
        return json.loads(resp.read().decode('utf-8')), resp.headers

def todos(path, extra='context=edit'):
    out, page = [], 1
    while True:
        sep = '&' if '?' in path else '?'
        try:
            d, h = get(f'{B}{path}{sep}per_page=100&page={page}&{extra}')
        except urllib.error.HTTPError as e:
            if e.code == 400 and page > 1: break
            raise
        if not isinstance(d, list): return d
        out += d
        if page >= int(h.get('X-WP-TotalPages') or 1): break
        page += 1
    return out

def guardar(nombre, datos):
    with open(os.path.join(DEST, nombre + '.json'), 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    resumen[nombre] = len(datos) if isinstance(datos, list) else 'objeto'

tipos, _ = get(B + '/wp/v2/types?context=edit')
guardar('tipos', tipos)
for slug, t in tipos.items():
    base = t.get('rest_base'); ns = t.get('rest_namespace', 'wp/v2')
    if not base: continue
    try:
        estado = '&status=any' if slug not in ('attachment', 'nav_menu_item', 'wp_font_face', 'wp_font_family') else ''
        guardar('tipo_' + slug, todos(f'/{ns}/{base}', 'context=edit' + estado))
    except Exception as e:
        resumen['tipo_' + slug] = f'ERROR {e}'
taxs, _ = get(B + '/wp/v2/taxonomies?context=edit')
for slug, t in taxs.items():
    try: guardar('tax_' + slug, todos(f"/{t.get('rest_namespace','wp/v2')}/{t['rest_base']}"))
    except Exception as e: resumen['tax_' + slug] = f'ERROR {e}'
for nombre, path in [('ajustes', '/wp/v2/settings'), ('menus', '/wp/v2/menus'), ('ubicaciones_menu', '/wp/v2/menu-locations'),
                     ('usuarios', '/wp/v2/users'), ('complementos', '/wp/v2/plugins'), ('temas', '/wp/v2/themes'),
                     ('sidebars', '/wp/v2/sidebars'), ('widgets', '/wp/v2/widgets')]:
    try: guardar(nombre, todos(path))
    except Exception as e: resumen[nombre] = f'ERROR {e}'
# Formularios de Contact Form 7, cada uno completo
try:
    lista, _ = get(B + '/contact-form-7/v1/contact-forms?per_page=100')
    forms = []
    for f in lista:
        d, _ = get(f"{B}/contact-form-7/v1/contact-forms/{f['id']}")
        forms.append(d)
    guardar('cf7_formularios', forms)
except Exception as e:
    resumen['cf7_formularios'] = f'ERROR {e}'
# (Rank Math no da getHead por la API: lo que ve Google queda en el HTML público de abajo)
json.dump(resumen, open(os.path.join(DEST, '_resumen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Carpeta:', DEST)
for k, v in resumen.items(): print(f'  {k}: {v}')
# HTML público de cada página del mapa del sitio, en español y en inglés (TranslatePress guarda
# las traducciones en tablas propias que la API no da: esto deja al menos cómo se ven)
import re
os.makedirs(os.path.join(DEST, 'html-publico'), exist_ok=True)
def pub(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'respaldo-local'}), timeout=60).read().decode('utf-8', 'ignore')
urls = []
for sm in re.findall(r'<loc>([^<]+)</loc>', pub('https://cratingexpress.com/sitemap_index.xml')):
    urls += re.findall(r'<loc>([^<]+)</loc>', pub(sm))
urls = [u for u in dict.fromkeys(urls) if not re.search(r'\.(jpe?g|png|webp|gif|svg)$', u, re.I)]
ok = 0
for u in urls + [u.replace('https://cratingexpress.com/', 'https://cratingexpress.com/en/', 1) for u in urls]:
    try:
        n = re.sub(r'[^a-z0-9]+', '_', u.split('//')[1].lower()).strip('_')[:120]
        open(os.path.join(DEST, 'html-publico', n + '.html'), 'w', encoding='utf-8').write(pub(u)); ok += 1
    except Exception as e:
        print('  falló', u, e)
print(f'  html-publico: {ok} de {2*len(urls)}')
