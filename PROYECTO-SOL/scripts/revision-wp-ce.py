"""Revisión completa del sitio tras cada cambio: compara contra la copia de la mañana."""
import json, re, time, urllib.request, sys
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
previsto=open(BK+'/cf7_15397_paso1_previsto.txt',encoding='utf-8',newline='').read()
ESP_EN=sys.argv[1] if len(sys.argv)>1 else 'Elija una opción'
f=api('/contact-form-7/v1/contact-forms/15397'); P=f['properties']
chk('formulario cotización = texto previsto (paso 1)', P['form']['content'].replace(chr(13),'')==previsto.replace(chr(13),''))
chk('campos del formulario iguales a la tanda 1 (mismos nombres)', [x['name'] for x in P['form']['fields']]==[x['name'] for x in desp['properties']['form']['fields']])
for k in ('mail','mail_2','messages','additional_settings'): chk(f'cotización: {k} igual a la copia', P[k]==copia[15397]['properties'][k])
z=P['ctz_zapier']; zc=copia[15397]['properties']['ctz_zapier']
chk('envío a n8n activo y con la misma dirección/método/correo', all(z.get(k)==zc[k] for k in zc), json.dumps({k:z.get(k) for k in ('activate','send_mail','custom_method')}))
chk('formulario Contáctenos intacto', api('/contact-form-7/v1/contact-forms/15393')['properties']==copia[15393]['properties'])
pages_now={p['id']:p['modified_gmt'] for p in api('/wp/v2/pages?per_page=100&context=edit&status=any')}
pages_bk={p['id']:p['modified_gmt'] for p in json.load(open(BK+'/tipo_page.json',encoding='utf-8'))}
chk('ninguna página modificada', pages_now==pages_bk, str([i for i in pages_now if pages_now[i]!=pages_bk.get(i)]))
plug_now=sorted((p['plugin'],p['status'],p['version']) for p in api('/wp/v2/plugins'))
plug_bk=sorted((p['plugin'],p['status'],p['version']) for p in json.load(open(BK+'/complementos.json',encoding='utf-8')))
chk('complementos iguales (estado y versión)', plug_now==plug_bk)
for lang,u in (('ES','https://cratingexpress.com/cotizacion-gratis/'),('EN','https://cratingexpress.com/en/cotizacion-gratis/')):
    h=pub(u); fm=h[h.find('wpcf7-f15397'):]
    tel=re.search(r'<input[^>]*name="telefono"[^>]*>',fm).group(0); fe=re.search(r'<input[^>]*name="Fecha"[^>]*>',fm).group(0)
    vac=re.findall(r'<option value=""[^>]*>([^<]*)</option>',fm)
    esperado=ESP_EN if lang=='EN' else 'Elija una opción'
    vals=re.findall(r'<option value="([^"]+)"',fm)
    chk(f'{lang}: teléfono obligatorio', 'aria-required="true"' in tel)
    chk(f'{lang}: fecha sin días pasados', 'min="' in fe)
    chk(f'{lang}: opción vacía en su idioma', len(vac)==2 and all(esperado in v for v in vac), str(vac))
    chk(f'{lang}: valores que recibe el CRM siguen en español', 'Cajones Cerrados' in vals and 'Gubierno' in vals and 'Comercial' in vals)
    chk(f'{lang}: sin nota de Internet Explorer', 'xplorer' not in fm)
    chk(f'{lang}: página responde y trae el formulario', 'wpcf7-f15397' in h and 'Enviar Cotizacion' in h or 'Send' in fm)
# Tanda 2 (CSS del celular): el archivo de Divi que cargan todas las páginas trae lo de siempre + el bloque del formulario.
_cssurl = re.findall(r'https://cratingexpress\.com/wp-content/et-cache/global/et-divi-customizer-global\.min\.css\?ver=\d+', pub('https://cratingexpress.com/cotizacion-gratis/'))
_css = pub(_cssurl[0]) if _cssurl else ''
chk('CSS: lo que ya tenía el sitio sigue (formularios, menú)', all(k in _css for k in ('formulario-responsivo', 'boton-resaltado', 'menu-cta', 'wpcf7-submit:hover', 'et-fixed-header')))
chk('CSS: bloque del formulario en el celular (tabla y botones)', '@media (max-width:767px){div[id^="wpcf7-f15397-"]' in _css and all(k in _css for k in ('wpcf7-f15397-"] table{width:100%', 'wpcf7-f15397-"] .wpcf7-submit', 'wpcf7-f15397-"] .wpcf7-file')))
print('\nRESULTADO:', 'TODO BIEN' if ok else 'HAY FALLAS')
