# Prueba de la habilidad ordenar-tareas-notion sin que la usuaria tenga que copiar nada.
# 1) Pasa la versión del repo al Grillo. 2) Le pide que ordene las tareas en modo de una sola orden (-z),
# que imprime solo la respuesta final. 3) Guarda la respuesta y el informe de uso (qué modelo contestó)
# en pruebas\salidas\ (fuera de git: trae tareas reales de Notion y el repo es público).
# Se puede correr desde la terminal del panel de la app de Claude (ve la carpeta real de Hermes);
# NO desde el Bash de Claude Code, que ve una copia aparte (ítem 801).
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$repo = "C:\SOLANGE RESPALDOS\PROYECTO_SOL GIT RESPALDO\PROYECTO-SOL\hermes"
$salidas = "$repo\pruebas\salidas"
$fecha = Get-Date -Format "yyyyMMdd-HHmm"
New-Item -ItemType Directory -Force $salidas | Out-Null

& "$repo\3-actualizar-grillo.ps1"

Set-Location "$env:LOCALAPPDATA\hermes\profiles\prueba-mda\workspace"
$inicio = Get-Date
$respuesta = & "$env:LOCALAPPDATA\hermes\bin\hermes.exe" -p prueba-mda -z "Ordená mis tareas de Notion para hoy." --usage-file "$salidas\ordenar-$fecha-uso.json" 2>&1
$minutos = [math]::Round(((Get-Date) - $inicio).TotalMinutes, 1)
$respuesta | Out-File -Encoding utf8 "$salidas\ordenar-$fecha.txt"
Write-Host "Listo en $minutos min. Respuesta: $salidas\ordenar-$fecha.txt"
