"""Ítem 850 (17-dic): «🤖 OpenAI: Último Respaldo» de 11 flujos pasa de gpt-4.1-mini (se apaga el 14-ene-2027) a gpt-6-luna.
El modelo nuevo rechaza max_tokens y temperature: van max_completion_tokens y la temperatura por defecto.
Uso: python parche_respaldo_openai.py preparar | aplicar
"""
import json, sys, os, re, subprocess, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(AQUI, '..', 'respaldos-locales', 'respaldo-openai-2026-12-17'); os.makedirs(D, exist_ok=True)
sec = dict(l.split('=', 1) for l in open(os.path.join(AQUI, '..', '..', '.secrets.local.md'), encoding='utf-8').read().splitlines() if '=' in l and l[0].isupper())
IDS = 'YI9EfJYcWJN4bbM9 62tIvF0snsrMj0sM wyO1f93A66imn9qw nHawWPIIu51ABBgl 17mc8CJkKH2qzsdA Xqb5sXsFDRz0Diys otycsrxrMEMuxuwD S62o0wcXq8Wfj67S FYKfTJBfgwsMpJV7 J8qbKOF7t4GnhRDT 6UWT1GHKZVvCDcc6'.split(); NODO = '🤖 OpenAI: Último Respaldo'
def api(p, m='GET', b=None):
    r = urllib.request.Request('https://n8n.mdarthurdigital.com/api/v1/workflows/' + p, method=m, data=None if b is None else json.dumps(b).encode(), headers={'X-N8N-API-KEY': sec['N8N_API_TOKEN'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'diag'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
ruta = lambda i, x: os.path.join(D, f'{i}-{x}.json')
JS = r"""const e=require('fs').readFileSync(0,'utf8').replace(/^=\{\{/,'').replace(/\}\}\s*$/,'');
const j=new Proxy({},{get:(t,k)=>k==='groqBody'?{model:'x',messages:[{role:'user',content:'z'}],temperature:.5,max_tokens:3000,reasoning_effort:'low',response_format:{type:'json_object'}}:k==='choices'?[]:k==='toJSON'?undefined:'texto'});
const $=()=>({item:{json:j},first:()=>({json:j})});const b=JSON.parse(new Function('$','$json','return '+e)($,j));
const ok=b.model==='gpt-6-luna'&&b.messages.length&&b.max_completion_tokens>=2000&&!('temperature' in b)&&!('max_tokens' in b)&&!('reasoning_effort' in b);
console.log(ok?'bien':'MAL',Object.keys(b).join(','),b.max_completion_tokens);process.exit(ok?0:1)"""
for i in IDS:
    if sys.argv[1] == 'preparar':
        w = api(i); json.dump(w, open(ruta(i, 'antes'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        n = next(n for n in w['nodes'] if n['name'] == NODO); c = n['parameters']['jsonBody']; assert c.count('gpt-4.1-mini') == 1
        c = c.replace('gpt-4.1-mini', 'gpt-6-luna')
        if 'groqBody' in c:
            g = re.search(r'\.\.\.(\$\(.*?\)\.first\(\)\.json\.groqBody)', c).group(1)
            assert c.count('reasoning_effort: undefined') == 1; c = c.replace('reasoning_effort: undefined', f'reasoning_effort: undefined, temperature: undefined, max_tokens: undefined, max_completion_tokens: {g}.max_tokens || {g}.max_completion_tokens || 4000')
        else:
            c, a = re.subn(r'''(["']?)max_tokens\1(\s*:)''', r'\1max_completion_tokens\1\2', c); c, b = re.subn(r'''["']?temperature["']?\s*:\s*[\d.]+\s*,\s*|,\s*["']?temperature["']?\s*:\s*[\d.]+''', '', c); assert (a, b) == (1, 1), (i, a, b)
        n['parameters']['jsonBody'] = c; r = subprocess.run(['node', '-e', JS], input=c.encode(), capture_output=True); print(w['name'], '|', r.stdout.decode().strip() or r.stderr.decode()[:300]); assert r.returncode == 0
        json.dump(w, open(ruta(i, 'despues'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    else:
        a, d = (json.load(open(ruta(i, x), encoding='utf-8')) for x in ('antes', 'despues')); v = api(i); assert v['versionId'] == a['versionId'], 'cambió desde preparar'
        ok = ('executionOrder', 'errorWorkflow', 'timezone', 'saveManualExecutions', 'saveDataSuccessExecution', 'saveDataErrorExecution', 'saveExecutionProgress', 'executionTimeout', 'callerPolicy')
        api(i, 'PUT', {'name': d['name'], 'nodes': d['nodes'], 'connections': d['connections'], 'settings': {x: y for x, y in d['settings'].items() if x in ok}}); v = api(i)
        print(v['name'], '| activo', v['active'], '| cambió solo:', [x['name'] for x, y in zip(v['nodes'], a['nodes']) if x != y], '| igual a lo probado', v['nodes'] == d['nodes'] and v['connections'] == a['connections'], '| settings', v['settings'] == a['settings'])
