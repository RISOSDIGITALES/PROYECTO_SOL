#!/usr/bin/env bash
# Copia la clave de Groq de .secrets.local.md (GROQ_API_KEY_HERMES) al .env del perfil prueba-mda de Hermes local.
# La clave nunca se muestra en pantalla.
set -e
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
CLAVE="$(grep '^GROQ_API_KEY_HERMES=' "$RAIZ/.secrets.local.md" | cut -d= -f2- | tr -d '\r')"
[ -n "$CLAVE" ] || { echo "Falta la clave: pegala después de GROQ_API_KEY_HERMES= en .secrets.local.md"; exit 1; }
ENV="$LOCALAPPDATA/hermes/profiles/prueba-mda/.env"
grep -v '^GROQ_API_KEY=' "$ENV" 2>/dev/null > "$ENV.tmp" || true
printf 'GROQ_API_KEY=%s\n' "$CLAVE" >> "$ENV.tmp"
mv "$ENV.tmp" "$ENV"
echo "Clave cargada en el perfil prueba-mda (${#CLAVE} caracteres)."
