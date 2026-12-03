#!/usr/bin/env bash
# Copia las claves de .secrets.local.md al .env del perfil prueba-mda (Grillo) de Hermes local.
#   GROQ_API_KEY_HERMES   -> GROQ_API_KEY   (respaldo)
#   GEMINI_API_KEY_HERMES -> GEMINI_API_KEY (principal)
# Las claves nunca se muestran en pantalla.
set -e
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
ENV="$LOCALAPPDATA/hermes/profiles/prueba-mda/.env"
touch "$ENV"
cargar() {  # $1 = nombre en .secrets.local.md, $2 = nombre en el .env de Hermes
  local v
  v="$(grep "^$1=" "$RAIZ/.secrets.local.md" | cut -d= -f2- | tr -d '\r')"
  if [ -z "$v" ]; then echo "$2: falta (pegala después de $1= en .secrets.local.md)"; return; fi
  grep -v "^$2=" "$ENV" > "$ENV.tmp" || true
  printf '%s=%s\n' "$2" "$v" >> "$ENV.tmp"
  mv "$ENV.tmp" "$ENV"
  echo "$2: cargada (${#v} caracteres)"
}
cargar GROQ_API_KEY_HERMES GROQ_API_KEY
cargar GEMINI_API_KEY_HERMES GEMINI_API_KEY
