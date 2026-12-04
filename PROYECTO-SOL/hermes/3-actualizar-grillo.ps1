# Copia la personalidad, el contexto y la configuración de Grillo desde el repositorio
# al Hermes de la usuaria (el que está fuera de la app de Claude, ítem 753).
# Correr desde una PowerShell normal, no desde Claude Code (desde ahí se copia a otra carpeta).
$repo = "C:\SOLANGE RESPALDOS\PROYECTO_SOL GIT RESPALDO\PROYECTO-SOL\hermes"
$perfil = "$env:LOCALAPPDATA\hermes\profiles\prueba-mda"
$fecha = Get-Date -Format "yyyyMMdd-HHmm"

Copy-Item "$perfil\config.yaml" "$perfil\config.yaml.respaldo-$fecha"
Copy-Item "$repo\SOUL-mda-borrador.md" "$perfil\SOUL.md"
Copy-Item "$repo\AGENTS-mda-prueba.md" "$perfil\workspace\AGENTS.md"
Copy-Item "$repo\config-prueba-mda.yaml" "$perfil\config.yaml"
Write-Host "Grillo actualizado. Respaldo de la configuración anterior: config.yaml.respaldo-$fecha"
