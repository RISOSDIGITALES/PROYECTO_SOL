# Abre a Grillo (Hermes, perfil prueba-mda) desde una PowerShell normal.
# Hermes tiene que estar instalado fuera de la app de Claude (ver ítem 753 del CLAUDE.md).
Set-Location "$env:LOCALAPPDATA\hermes\profiles\prueba-mda\workspace"
& "$env:LOCALAPPDATA\hermes\bin\hermes.exe" -p prueba-mda
