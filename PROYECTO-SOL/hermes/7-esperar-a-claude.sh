#!/usr/bin/env bash
# Lo corre Grillo después de dejar para-claude-TEMA.md: espera la respuesta y la muestra.
# Uso: bash 7-esperar-a-claude.sh TEMA [segundos]   (por defecto 150)
t="${1:?falta el tema}"; max="${2:-150}"
cd "$(dirname "$0")/pruebas/salidas/buzon" || exit 1
p="para-claude-$t.md"; r="de-claude-$t.md"
[ -f "$p" ] || { echo "ERROR: no existe $p. Primero escribi el pedido con ese nombre."; exit 1; }
while [ "$SECONDS" -lt "$max" ]; do
  if [ -s "$r" ] && [ ! "$p" -nt "$r" ]; then
    sleep 1; echo "RESPUESTA DE CLAUDE:"; cat "$r"; exit 0
  fi
  latido=$(stat -c %Y .timbre-activo 2>/dev/null || echo 0)
  if [ $(( $(date +%s) - latido )) -gt 20 ]; then
    echo "CLAUDE NO ESTA ESCUCHANDO: el pedido queda guardado. Decile a Sol que le pida a Claude: encende el timbre."; exit 2
  fi
  sleep 2
done
echo "TODAVIA SIN RESPUESTA: Claude esta escuchando pero sigue trabajando. Corre este mismo comando otra vez (maximo 4 veces)."
exit 3
