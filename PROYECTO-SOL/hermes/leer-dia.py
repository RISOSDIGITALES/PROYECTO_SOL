# Muestra solo lo de un día del CLAUDE.md del repositorio (para el borrador del reporte de Grillo). Solo lee.
# Uso: python3 leer-dia.py [AAAA-MM-DD]   (sin fecha: hoy)
import sys, re, datetime, pathlib
sys.stdout.reconfigure(encoding="utf-8")
d = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
f = datetime.date.fromisoformat(d)
raiz = pathlib.Path(__file__).resolve().parents[2]
lin = (raiz / "CLAUDE.md").read_text(encoding="utf-8").splitlines()
corto = f"{f.day}-" + "ene feb mar abr may jun jul ago sep oct nov dic".split()[f.month - 1]
def parte(l):  # en renglones cortos, para que el lector no los corte
    import textwrap; return "\n".join(textwrap.wrap(l, 200))
items = [l for l in lin if re.match(r"\d+\. \*\*", l) and f"({d})" in l]
print(f"=== ITEMS DEL CHANGELOG DEL {d}: {len(items)} ===")
for l in items: print(parte(l) + "\n")
i = next((n for n, l in enumerate(lin) if l.startswith("**Para la próxima sesión")), None)
j = next((n for n, l in enumerate(lin) if l.startswith("## Qué es este proyecto")), len(lin))
print(f"=== PENDIENTES QUE NOMBRAN EL {corto} (pueden traer lineas ya aprobadas para Don Marc) ===")
if i is not None:
    for l in lin[i + 1:j]:
        if re.search(rf"(?<!\d){corto}\b", l): print(parte(l) + "\n")
r = [n for n, l in enumerate(lin) if re.match(r"### \d{4}-\d\d-\d\d", l) and d not in l]
if r:
    fin = next((n for n in range(r[0] + 1, len(lin)) if lin[n].startswith("### ")), len(lin))
    print("=== ULTIMO REPORTE (solo ejemplo de tono y largo; no copies su contenido) ===")
    for l in lin[r[0]:fin]: print(parte(l))
