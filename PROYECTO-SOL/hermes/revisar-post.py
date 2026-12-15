# Controles de un post que no necesitan criterio: largo, hashtags, enlace, cifras, teléfono. Solo lee.
# Uso: python3 revisar-post.py RED [EMPRESA] < texto      RED: facebook | instagram | linkedin | tiktok
# Compara las cifras con el perfil y los servicios de la empresa en G54 (lectura pública, sin clave).
import sys, re, json, urllib.request
sys.stdout.reconfigure(encoding="utf-8"); sys.stdin.reconfigure(encoding="utf-8")
red = (sys.argv[1] if len(sys.argv) > 1 else "").lower()
emp = sys.argv[2] if len(sys.argv) > 2 else "1"
if red not in ("facebook", "instagram", "linkedin", "tiktok"): sys.exit("ERROR: falta la red (facebook, instagram, linkedin o tiktok)")
plano = lambda t: re.sub(r"[\u2010-\u2015\u2212]", "-", t).replace("\u00a0", " ").replace("\u202f", " ")  # la IA usa guiones y espacios especiales
post = plano(sys.stdin.read()).strip()
if len(post) < 20: sys.exit("ERROR: no llegó el texto del post")
def g(u):
    r = urllib.request.Request("https://apigrowth.mdarthurdigital.com/api/n8n/companies/" + u, headers={"User-Agent": "grillo", "Accept": "application/json"})
    d = json.loads(urllib.request.urlopen(r, timeout=40).read()); return d.get("data", d)
try:
    e = g(emp); s = g(emp + "/productos-servicios")
    campos = ["name", "description", "value_proposition", "products_services", "target_market", "base_city", "coverage", "certification", "address", "business_hours", "phones", "website"]
    datos = "\n".join(f"{k}: {e[k]}" for k in campos if e.get(k)) + "\nSERVICIOS:\n" + "\n".join(f"- {x['name']}: {x.get('description') or ''}" for x in s if x.get("is_active", True))
except Exception as x:
    e, datos = {}, None; print(f"AVISO: no pude leer los datos de la empresa ({x}); las cifras quedan sin comparar.\n")
if datos: datos = plano(datos)
F, B = [], []
def ver(ok, bien, mal): (B if ok else F).append(bien if ok else mal)
tags = re.findall(r"#\w+", post); urls = re.findall(r"(?:https?://|www\.)\S+|\b[\w-]+\.(?:com|net|org)\b\S*", post)
lin = [l.strip() for l in post.splitlines() if l.strip()]
cuerpo = [l for l in lin if not re.fullmatch(r"(#\w+\s*)+", l) and not any(u in l for u in urls)]
n = len(re.findall(r"\w+", " ".join(cuerpo))); gancho = len(re.findall(r"\w+", re.split(r"(?<=[.!?])\s", lin[0])[0]))
ver(gancho <= 14, f"Primera frase: {gancho} palabras.", f"MENOR: la primera frase tiene {gancho} palabras (máximo 12).")
if red == "tiktok":
    c = len(" ".join(cuerpo)); ver(c <= 420, f"Largo: {c} letras.", f"MEDIO: {c} letras; en TikTok va corto (300 más la primera frase y el llamado).")
    ver(not urls, "Sin enlace, como va en TikTok.", "MEDIO: tiene un enlace y en TikTok no se puede tocar; va «enlace del perfil».")
    ver(3 <= len(tags) <= 5, f"{len(tags)} hashtags.", f"MENOR: {len(tags)} hashtags; en TikTok van de 3 a 5.")
else:
    ver(n <= 220, f"Largo: {n} palabras.", f"MENOR: {n} palabras (máximo 200).")
    ver(bool(urls), f"Enlace: {', '.join(urls[:2])}", "MEDIO: no tiene enlace.")
    if red != "linkedin": ver(8 <= len(tags) <= 12, f"{len(tags)} hashtags.", f"MENOR: {len(tags)} hashtags; van 10.")
gen = [t for t in tags if t.lower() in ("#fyp", "#parati", "#foryou", "#foryoupage", "#viral", "#trending", "#love", "#instagood", "#follow", "#like")]
ver(not gen, "Sin hashtags genéricos.", f"MENOR: hashtags genéricos: {' '.join(gen)}")
emo = re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", post); tope = {"linkedin": 0, "tiktok": 2}.get(red)
if tope is not None: ver(len(emo) <= tope, f"Emojis: {len(emo)}.", f"MENOR: {len(emo)} emojis; en {red} van {tope} como máximo.")
tu = re.findall(r"\b(?:tú|tu|tus|contigo|contáctanos|escríbenos|pide|solicita)\b", post, re.I); us = re.findall(r"\b(?:usted|ustedes|contáctenos|escríbanos|pida|solicite)\b", post, re.I)
ver(not (tu and us), "No mezcla tú y usted.", f"MEDIO: mezcla tú y usted ({tu[0]} / {us[0]})." if tu and us else "")
sinurl = re.sub("|".join(map(re.escape, urls)) or r"$^", " ", post)
tel = re.findall(r"\+?1?[\s(-]*\d{3}[\s).-]+\d{3}[\s.-]+\d{4}", sinurl)
for t in tel:
    d = re.sub(r"\D", "", t)[-10:]; ok = d in re.sub(r"\D", "", str(e.get("phones", "")))
    ver(ok, f"Teléfono {t.strip()} está en el perfil.", f"GRAVE: el teléfono {t.strip()} no está en el perfil de la empresa.")
    sinurl = sinurl.replace(t, " ")
if datos:
    for m in re.finditer(r"\$?\s?\d[\d.,]*\s?(?:%|\w+)?", sinurl):
        c = m.group().strip(); num = re.search(r"\d[\d.,]*", c).group().rstrip(".,")
        if sinurl[max(0, m.start() - 5):m.start()].upper().endswith(("ISPM-", "ISPM", "ISPM ", "NIMF-", "NIMF ")) and num == "15": continue
        base = re.sub(r"(?:ISPM|NIMF)[\s-]*15", "", datos, flags=re.I)
        pat = (r"\$\s?" if "$" in c else r"(?<![\d$])") + re.escape(num) + (r"\s?%" if "%" in c else r"(?![\d%])")
        ok = re.search(pat, base) is not None
        ver(ok, f"La cifra «{c}» aparece en el perfil: comprobá que diga lo mismo.", f"GRAVE: la cifra «{c}» no está en los datos de la empresa.")
riesgo = r"garant|años|experiencia|almac[eé]n|bodega|flota|maquinaria|premi|l[ií]der|mejor|certific|testimoni|clientes|gratis|descuento|oferta|warehouse|years|guarantee|award|free|leading|best"
frases = [f.strip() for f in re.split(r"(?<=[.!?])\s|\n", sinurl) if re.search(riesgo, f, re.I) and not f.strip().startswith("#")]
# Palabras que afirman algo grande: si los datos no las mencionan, es inventado.
fuertes = r"almac[eé]n\w*|bodegas?|warehouses?|flotas?|fleet|garant\w+|guarantee\w*|premi(?:o|os|ad\w+)|awards?|testimoni\w+|testimonials?|descuentos?|discounts?|ofertas?|gratis|gratuit\w+|for free|l[ií]der(?:es)?|leading"
if datos:
    vistas = set()
    for f in re.split(r"(?<=[.!?])\s|\n", sinurl):
        for p in re.findall(fuertes, f, re.I):
            if p.lower()[:5] in vistas or re.search(rf"\b{re.escape(p)}(?:s|es)?\b", datos, re.I): continue
            vistas.add(p.lower()[:5]); F.append(f"GRAVE: «{f.strip()}»: dice «{p}» y los datos de la empresa no lo mencionan.")
print("=== FALLAS SEGURAS (copialas tal cual) ===\n" + ("\n".join(F) or "ninguna"))
print("\n=== BIEN ===\n" + "\n".join(B))
print("\n=== FRASES PARA COMPARAR CON LOS DATOS (decidí vos) ===\n" + ("\n".join("- " + f for f in frases) or "ninguna"))
if datos: print("\n=== DATOS REALES DE LA EMPRESA ===\n" + datos[:7000])
