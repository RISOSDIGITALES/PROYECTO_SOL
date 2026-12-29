"""Publica el Éxodo vigente en https://exodo-g54.netlify.app (enlace fijo para el ingeniero).

Uso: python PROYECTO-SOL/scripts/publicar-exodo.py
Lee NETLIFY_AUTH_TOKEN de .secrets.local.md. Sube g54/exodo/exodo-g54-VIGENTE.html como index.html.
"""
import io
import json
import pathlib
import urllib.request
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SITIO = "abea6086-e10f-4adf-acaf-bec6113709fa"  # exodo-g54
HTML = RAIZ / "PROYECTO-SOL" / "g54" / "exodo" / "exodo-g54-VIGENTE.html"

token = next(
    l.split("=", 1)[1].strip()
    for l in (RAIZ / ".secrets.local.md").read_text(encoding="utf-8").splitlines()
    if l.startswith("NETLIFY_AUTH_TOKEN=")
)
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w") as z:
    z.writestr("index.html", HTML.read_bytes())
    # Sin esto, Netlify servía el sitio como texto plano (29-dic).
    z.writestr("_headers", "/*\n  Content-Type: text/html; charset=UTF-8\n")
req = urllib.request.Request(
    f"https://api.netlify.com/api/v1/sites/{SITIO}/deploys",
    data=buf.getvalue(),
    headers={"Authorization": f"Bearer {token}", "Content-Type": "application/zip"},
    method="POST",
)
d = json.load(urllib.request.urlopen(req))
print("Publicado:", d.get("state"), "→ https://exodo-g54.netlify.app")
