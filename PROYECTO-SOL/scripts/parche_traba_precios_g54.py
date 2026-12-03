"""Ítem 751 (3-dic): traba de precios de la plataforma en Community AI (62tIvF0snsrMj0sM) y Sales AI (otycsrxrMEMuxuwD).

Uso: python parche_traba_precios_g54.py <community|sales> <entrada.json> <salida.json>
Parchea un export del workflow (no toca n8n). El código de la traba vive en traba_precios_g54.js.
"""
import json, sys, os

MARCA = '// 3-dic (ítem 751): traba de precios'
FUNCION = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'traba_precios_g54.js'), encoding='utf-8').read().strip()

def reemplazar(code, viejo, nuevo):
    if code.count(viejo) != 1:
        raise SystemExit('no encontré exactamente una vez: ' + viejo[:60])
    return code.replace(viejo, nuevo, 1)

def community(code):
    ancla = "try { const bc = $('⚙️ G54: Bot Config').first().json; systemPromptBot = (bc?.data || bc)?.system_prompt || ''; } catch (e) {}"
    code = reemplazar(code, ancla, ancla + "\n" + FUNCION + "\n"
        "const trabaPrecios = quitarPreciosNoAutorizados(respuesta, [ctxFiltro.promptSistema || '', systemPromptBot, JSON.stringify(perfilRaw.data || perfilRaw || {})].join('\\n'));\n")
    code = reemplazar(code, "const filtro = filtrarRespuesta(respuesta, {", "const filtro = filtrarRespuesta(trabaPrecios.msg, {")
    code = reemplazar(code, "  filtro_motivos: filtro.motivos\n", "  filtro_motivos: filtro.motivos,\n  precios_quitados: trabaPrecios.quitados\n")
    return code

def sales(code):
    ancla = "const ctx = $('🔧 Preparar Contexto IA').item.json;"
    code = reemplazar(code, ancla, ancla + "\n" + FUNCION + "\n"
        "const catTxt = typeof ctx.catalogoProductos === 'string' ? ctx.catalogoProductos : JSON.stringify(ctx.catalogoProductos || '');\n"
        "const trabaPrecios = quitarPreciosNoAutorizados(result.mensaje || '', [ctx.promptSistema || '', catTxt, ctx.empresa_descripcion || '', ctx.bienvenida || '', ctx.followup24 || '', ctx.followup72 || ''].join('\\n'));\n"
        "if (trabaPrecios.cambiado) result.mensaje = trabaPrecios.msg;\n")
    code = reemplazar(code, "  nuevoHistorial\n} }];", "  nuevoHistorial,\n  preciosQuitados: trabaPrecios.quitados\n} }];")
    return code

NODOS = {'community': ('🔍 Parsear Respuesta Community AI', community), 'sales': ('🔍 Parsear Respuesta IA', sales)}

def parchear_workflow(cual, wf):
    nombre, fn = NODOS[cual]
    n = [x for x in wf['nodes'] if x['name'] == nombre]
    if len(n) != 1:
        raise SystemExit('nodo no encontrado: ' + nombre)
    code = n[0]['parameters']['jsCode']
    if MARCA in code:
        raise SystemExit('ya estaba parcheado')
    n[0]['parameters']['jsCode'] = fn(code)
    return wf

if __name__ == '__main__':
    cual, ent, sal = sys.argv[1:4]
    wf = json.load(open(ent, encoding='utf-8'))
    json.dump(parchear_workflow(cual, wf), open(sal, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', cual)
