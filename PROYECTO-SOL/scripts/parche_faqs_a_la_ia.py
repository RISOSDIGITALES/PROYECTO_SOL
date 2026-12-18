"""18-dic (ítem 860): la IA de Sales AI y Community AI recibe las FAQ que cada empresa carga en G54 (bot-config «faqs»).
Antes solo veía el system_prompt. Solo se agrega si la empresa tiene FAQ, con tope de 12.000 caracteres.
Uso: python parche_faqs_a_la_ia.py preparar|aplicar   (respalda en respaldos-locales/; preparar no toca n8n)"""
import json, sys, os, subprocess, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales'); ET = 'faqs-ia-2026-12-18'
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
FAQS = ("const faqsTxt = x => (Array.isArray(x) ? x.map(y => typeof y === 'string' ? y : [y.pregunta || y.question || y.q, y.respuesta || y.answer || y.a].filter(Boolean).join(' ')).join('\\n') : (typeof x === 'string' ? x : '')).trim().slice(0, 12000);\n")
SECCION = "'PREGUNTAS FRECUENTES (respuestas oficiales del negocio; si una respuesta pone una condición, repetila):\\n'"
CAMBIOS = {
  'sales-ai': ('otycsrxrMEMuxuwD', '🔧 Preparar Contexto IA', [
    ("// Build prompt — replace placeholders\nconst promptSistema = promptTemplate\n",
     "// 18-dic (ítem 860): las FAQ que la empresa carga en G54 también van a la IA.\n" + FAQS +
     "const faqsEmpresa = faqsTxt(waConfig.faqs);\n"
     "// Build prompt — replace placeholders\nconst promptSistema = promptTemplate\n"),
    ("  .replace(/\\{\\{INSTRUCCIONES\\}\\}/g, instruccionesIA ? 'Instrucciones adicionales:\\n' + instruccionesIA : '')\n  .trim() +\n",
     "  .replace(/\\{\\{INSTRUCCIONES\\}\\}/g, instruccionesIA ? 'Instrucciones adicionales:\\n' + instruccionesIA : '')\n  .trim() +\n"
     "  (faqsEmpresa ? '\\n\\n' + " + SECCION + " + faqsEmpresa : '') +\n"),
  ]),
  'community-ai': ('62tIvF0snsrMj0sM', '🔧 Preparar Contexto Community AI', [
    ("  if (bc && bc.system_prompt) {\n    seccionPersonalidad = `PERSONALIDAD Y CONOCIMIENTO DEL NEGOCIO (tono real y datos reales de la empresa — úsalo como base):\n${bc.system_prompt}\n\n---\n\n`;\n  }\n",
     "  if (bc && bc.system_prompt) {\n    seccionPersonalidad = `PERSONALIDAD Y CONOCIMIENTO DEL NEGOCIO (tono real y datos reales de la empresa — úsalo como base):\n${bc.system_prompt}\n\n---\n\n`;\n  }\n"
     "  // 18-dic (ítem 860): las FAQ que la empresa carga en G54 también van a la IA.\n  " + FAQS.replace('\n', '\n  ') +
     "const faqsEmpresa = faqsTxt(bc && bc.faqs);\n"
     "  if (faqsEmpresa) seccionPersonalidad += " + SECCION + " + faqsEmpresa + '\\n\\n---\\n\\n';\n"),
  ]),
}
def api(wid, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
ruta = lambda f, x: os.path.join(RES, f'{f}-{x}-{ET}.json')
for f, (wid, nodo, reemplazos) in CAMBIOS.items():
    if sys.argv[1] == 'preparar':
        w = api(wid); json.dump(w, open(ruta(f, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False)
        n = next(n for n in w['nodes'] if n['name'] == nodo); c = n['parameters']['jsCode']
        for viejo, nuevo in reemplazos:
            assert c.count(viejo) == 1, (f, viejo[:60], c.count(viejo)); c = c.replace(viejo, nuevo)
        n['parameters']['jsCode'] = c; json.dump(w, open(ruta(f, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False)
        p = ruta(f, 'nodo') + '.js'; open(p, 'w', encoding='utf-8').write('async function x(){' + c + '\n}'); subprocess.run(['node', '--check', p], check=True); os.remove(p)
        print('preparado', f, w['active'])
    else:
        a, d = (json.load(open(ruta(f, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(wid); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(wid)
        print(f, 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones:', v['connections'] == a['connections'], 'vivo=probado:', v['nodes'] == d['nodes'])
