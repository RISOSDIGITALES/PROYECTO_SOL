# Le pasa a Grillo un mensaje escrito en un archivo y guarda su respuesta (modo de una sola orden, -z).
# Uso, desde la terminal del panel (NO desde el Bash de Claude):
#   powershell -ExecutionPolicy Bypass -File .\hermes\5-hablar-con-grillo.ps1 encargo-1
# Lee  pruebas\salidas\buzon\<nombre>.txt  y deja  <nombre>-respuesta.txt  en la misma carpeta (fuera de git).
param([Parameter(Mandatory=$true)][string]$nombre)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
$buzon = "$PSScriptRoot\pruebas\salidas\buzon"
$mensaje = (Get-Content "$buzon\$nombre.txt" -Raw -Encoding UTF8) -replace '"', "'"
Push-Location "$env:LOCALAPPDATA\hermes\profiles\prueba-mda\workspace"
$inicio = Get-Date
$r = & "$env:LOCALAPPDATA\hermes\bin\hermes.exe" -p prueba-mda -z $mensaje --usage-file "$buzon\$nombre-uso.json" 2>&1
Pop-Location
$r | Out-File -Encoding utf8 "$buzon\$nombre-respuesta.txt"
Write-Host "Listo en $([math]::Round(((Get-Date) - $inicio).TotalMinutes, 1)) min"
