"""Rutina de la mañana para Grillo (habilidad `rutina-manana`). Solo lee: no baja cambios, no toca n8n ni G54.
1) Repositorio: hace `git fetch` (solo actualiza la referencia del remoto) y dice si hay commits nuevos por bajar.
2) Diagnóstico: corre `scripts/diag-rutina.py` desde las 20:00 UTC del día hábil anterior (el lunes, desde el sábado)
   y separa lo normal de lo que hay que mirar. El diagnóstico lee sus claves por su cuenta: acá no se muestran nunca.
Uso: python3 rutina-manana.py            (o con una fecha: 2026-12-18T20:00:00Z)
Guarda el conteo de flujos en pruebas/salidas/rutina-ultimo.json para avisar si cambia."""
import subprocess, sys, re, json, pathlib, datetime
sys.stdout.reconfigure(encoding='utf-8')
AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parent.parent
ESTADO = AQUI / 'pruebas' / 'salidas' / 'rutina-ultimo.json'

def correr(cmd, cwd, timeout=300):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    return r.returncode, (r.stdout or '') + (r.stderr or '')

def desde_por_defecto():
    hoy = datetime.datetime.now(datetime.timezone.utc).date()
    atras = 2 if hoy.weekday() == 0 else 1  # lunes: desde el sábado
    return (hoy - datetime.timedelta(days=atras)).strftime('%Y-%m-%dT20:00:00Z')

ojo, bien = [], []

# 1) Repositorio
c, out = correr(['git', 'fetch', '--quiet'], REPO, 120)
if c:
    ojo.append('Repositorio: no pude consultar GitHub (' + out.strip().splitlines()[-1][:120] + ').')
else:
    _, st = correr(['git', 'status', '-sb'], REPO)
    primera = st.splitlines()[0] if st else ''
    detras = re.search(r'behind (\d+)', primera); delante = re.search(r'ahead (\d+)', primera)
    sucios = [l for l in st.splitlines()[1:] if l.strip()]
    if detras:
        ojo.append(f'Repositorio: hay {detras.group(1)} commit(s) nuevos en GitHub sin bajar (los baja Claude o Sol con `git pull`).')
    else:
        bien.append('Repositorio al día con GitHub.')
    if delante:
        ojo.append(f'Repositorio: hay {delante.group(1)} commit(s) de esta PC sin subir a GitHub (que Claude haga `git push`).')
    if sucios:
        ojo.append(f'Repositorio: {len(sucios)} archivo(s) cambiados sin confirmar en esta PC (trabajo sin guardar en git: que Claude lo revise, lo confirme y lo suba; no es un `git pull`).')

# 2) Diagnóstico
desde = sys.argv[1] if len(sys.argv) > 1 else desde_por_defecto()
c, diag = correr([sys.executable, str(REPO / 'PROYECTO-SOL' / 'scripts' / 'diag-rutina.py'), desde], REPO / 'PROYECTO-SOL')
lineas = [l for l in diag.splitlines() if l.strip() and not l.startswith('SIGUIENTE PASO')]
if c:
    ojo.append('Diagnóstico: no terminó. Última línea: ' + (lineas[-1][:200] if lineas else '(vacía)') + ' — pedírselo a Claude.')
else:
    previo = json.loads(ESTADO.read_text(encoding='utf-8')) if ESTADO.exists() else {}
    for l in lineas:
        if l.startswith('workflows:'):
            m = re.search(r'(\d+) \((\d+) activos\)', l)
            if m:
                total, act = int(m.group(1)), int(m.group(2))
                antes = previo.get('flujos')
                if antes and antes != [total, act]:
                    ojo.append(f'Flujos: ahora {total} ({act} activos); la vez anterior eran {antes[0]} ({antes[1]} activos).')
                else:
                    bien.append(f'{total} flujos ({act} activos).')
                ESTADO.parent.mkdir(parents=True, exist_ok=True)
                ESTADO.write_text(json.dumps({'flujos': [total, act], 'fecha': desde}), encoding='utf-8')
        elif l.startswith('ejecuciones desde'):
            bien.append('Corrieron: ' + l.split(' ', 3)[3])
        elif l.startswith('con error:'):
            (bien if l.strip() == 'con error: 0' else ojo).append('Errores en n8n: ' + l.split(':', 1)[1].strip())
        elif l.startswith('empresa'):
            (bien if 'posts en cola ninguno' in l and 'sin usar ninguna' in l and 'error' not in l else ojo).append(l)
        elif l.startswith('panel:'):
            (bien if 'sin cambios' in l else ojo).append('Panel de G54: ' + l.split(':', 1)[1].strip())
        elif l.startswith('docs'):
            (bien if ': igual a' in l else ojo).append(l)
        elif l.startswith('firma meta'):
            okf = 'secretos 0' in l and 'error' not in l
            (bien if okf else ojo).append(l)
        else:
            ojo.append('Línea sin clasificar del diagnóstico: ' + l[:200])

print(f'RUTINA DE LA MAÑANA (diagnóstico desde {desde})')
print('\nPARA MIRAR:' if ojo else '\nPARA MIRAR: nada.')
for x in ojo: print('- ' + x)
print('\nNORMAL:')
for x in bien: print('- ' + x)
print('\nSIGUIENTE PASO: los comentarios de Don Marc (habilidad comentarios-don-marc, entrada de ayer en Notion).')
