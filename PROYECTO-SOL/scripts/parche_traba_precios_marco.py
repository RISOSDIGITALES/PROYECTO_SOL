"""Ítem 750 (3-dic): agrega la traba de precios al nodo 🔍 Parsear Respuesta IA del 03 Generador IA de Marco.

Uso:
  python parche_traba_precios_marco.py <entrada.json> <salida.json>   -> parchea un export del workflow (no toca n8n)
El código de la traba vive en traba_precios_marco.js (misma carpeta).
"""
import json, sys, os

NODO = '🔍 Parsear Respuesta IA'
ANCLA = "mensaje = corregirAfirmaEnvio(mensaje, { clienteAcepta, yaNotificado, cotizacionEnviada: !!ctx.cotizacionEnviada, correo: datosRecolectados.correo_contacto, isEN: (ctx.idiomaConversacion || 'español') === 'inglés' });"
MARCA = '// 3-dic (ítem 750): traba de precios'

def parchear_codigo(code: str) -> str:
    if MARCA in code:
        raise SystemExit('ya estaba parcheado')
    if code.count(ANCLA) != 1:
        raise SystemExit('no encontré el punto de inserción exacto')
    funcion = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'traba_precios_marco.js'), encoding='utf-8').read().strip()
    llamada = (
        "\nlet precioInventadoQuitado = null;\n{\n"
        "  const rp = quitarPreciosInventados(mensaje, {\n"
        "    precioOk: datosRecolectados.precio_cotizado || ctx.datosRecolectados?.precio_cotizado || null,\n"
        "    isEN: (ctx.idiomaConversacion || 'español') === 'inglés',\n"
        "    faltaCorreo: !datosRecolectados.correo_contacto,\n"
        "  });\n"
        "  if (rp.cambiado) { mensaje = rp.msg; precioInventadoQuitado = rp.quitados; }\n}\n"
    )
    code = code.replace(ANCLA, ANCLA + '\n\n' + funcion + llamada, 1)
    vieja = "  origenCapturado,\n  nuevoHistorial"
    if code.count(vieja) != 1:
        raise SystemExit('no encontré el return final')
    code = code.replace(vieja, "  origenCapturado,\n  precioInventadoQuitado,\n  nuevoHistorial", 1)
    return code

def parchear_workflow(wf: dict) -> dict:
    n = [x for x in wf['nodes'] if x['name'] == NODO]
    if len(n) != 1:
        raise SystemExit('nodo no encontrado')
    n[0]['parameters']['jsCode'] = parchear_codigo(n[0]['parameters']['jsCode'])
    return wf

if __name__ == '__main__':
    wf = json.load(open(sys.argv[1], encoding='utf-8'))
    json.dump(parchear_workflow(wf), open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok')
