"""18-dic (ítem 859): el control de promesas de Sales AI y Community AI también lee las FAQ de la empresa (bot-config).
Antes no las leía, y la condición del «mismo día» de CE está justo ahí. No cambia lo que ve la IA ni lo que gasta.
Uso: python parche_faqs_en_control.py preparar|aplicar   (respalda en respaldos-locales/; preparar no toca n8n)"""
import json, sys, os, subprocess, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(AQUI, '..', 'respaldos-locales'); ET = 'faqs-2026-12-18'
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
FAQS = ("const faqsTxt = x => Array.isArray(x) ? x.map(y => typeof y === 'string' ? y : [y.pregunta || y.question || y.q, y.respuesta || y.answer || y.a].filter(Boolean).join(' ')).join('\\n') : (typeof x === 'string' ? x : '');\n")
CAMBIOS = {
  'sales-ai': ('otycsrxrMEMuxuwD', '🔍 Parsear Respuesta IA',
    "const trabaPromesas = quitarPromesasNoAutorizadas(result.mensaje || '', [ctx.promptSistema || '', catTxt,",
    FAQS + "let faqsEmpresa = ''; // las FAQ cargadas en G54 (ítem 859)\n"
    "for (const n of ['⚙️ Obtener WA Config G54', '⚙️ G54: Bot Config (Empresa)', '⚙️ Obtener WA Config (Empresa)']) { try { const r = $(n).item.json; const d = r?.data || r; if (d && d.faqs) { faqsEmpresa = faqsTxt(d.faqs); break; } } catch (e) {} }\n"
    "const trabaPromesas = quitarPromesasNoAutorizadas(result.mensaje || '', [ctx.promptSistema || '', catTxt, faqsEmpresa,"),
  'community-ai': ('62tIvF0snsrMj0sM', '🔍 Parsear Respuesta Community AI',
    "const trabaPromesas = quitarPromesasNoAutorizadas(trabaPrecios.msg, [ctxFiltro.promptSistema || '', systemPromptBot,",
    FAQS + "let faqsEmpresa = ''; // las FAQ cargadas en G54 (ítem 859)\n"
    "try { const bc = $('⚙️ G54: Bot Config').first().json; faqsEmpresa = faqsTxt((bc?.data || bc)?.faqs); } catch (e) {}\n"
    "const trabaPromesas = quitarPromesasNoAutorizadas(trabaPrecios.msg, [ctxFiltro.promptSistema || '', systemPromptBot, faqsEmpresa,"),
}
def api(wid, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + wid, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
ruta = lambda f, x: os.path.join(RES, f'{f}-{x}-{ET}.json')
for f, (wid, nodo, viejo, nuevo) in CAMBIOS.items():
    if sys.argv[1] == 'preparar':
        w = api(wid); json.dump(w, open(ruta(f, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False)
        n = next(n for n in w['nodes'] if n['name'] == nodo); c = n['parameters']['jsCode']; assert c.count(viejo) == 1, (f, c.count(viejo))
        n['parameters']['jsCode'] = c.replace(viejo, nuevo); json.dump(w, open(ruta(f, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False)
        p = ruta(f, 'nodo') + '.js'; open(p, 'w', encoding='utf-8').write('async function x(){' + n['parameters']['jsCode'] + '\n}'); subprocess.run(['node', '--check', p], check=True); os.remove(p)
        print('preparado', f, w['active'])
    else:
        a, d = (json.load(open(ruta(f, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(wid); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(wid, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(wid)
        print(f, 'activo:', v['active'], 'cambiaron:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], 'conexiones:', v['connections'] == a['connections'], 'vivo=probado:', v['nodes'] == d['nodes'])
