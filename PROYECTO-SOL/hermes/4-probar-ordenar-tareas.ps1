# Prueba de la habilidad ordenar-tareas-notion sin que la usuaria tenga que copiar nada.
# 1) Pasa la versión del repo al Grillo. 2) Le pide que ordene las tareas en modo de una sola orden (-z),
# que imprime solo la respuesta final. 3) Guarda la respuesta y el informe de uso (qué modelo contestó)
# en pruebas\salidas\ (fuera de git: trae tareas reales de Notion y el repo es público).
# Se puede correr desde la terminal del panel de la app de Claude (ve la carpeta real de Hermes);
# NO desde el Bash de Claude Code, que ve una copia aparte (ítem 801).
# Antes de empezar hace una llamada corta: si no contesta un modelo bueno en menos de 1 minuto, Google está
# saturado y no arranca (ítem 834). Al final dice si la prueba vale según qué modelo escribió la respuesta.
# -hermes: solo para probar este script con un Hermes simulado, sin gastar llamadas.
# -tope: segundos máximos del chequeo previo (60 por defecto; subirlo solo si la usuaria quiere correrla igual).
param([string]$hermes = "$env:LOCALAPPDATA\hermes\bin\hermes.exe", [int]$tope = 60)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$repo = "C:\SOLANGE RESPALDOS\PROYECTO_SOL GIT RESPALDO\PROYECTO-SOL\hermes"
$salidas = "$repo\pruebas\salidas"
$fecha = Get-Date -Format "yyyyMMdd-HHmm"
$buenos = @("gemini-3.5-flash", "gemini-flash-latest")
New-Item -ItemType Directory -Force $salidas | Out-Null

function Get-ModeloUsado($archivo) {
  if (-not (Test-Path $archivo)) { return "ninguno" }
  $uso = Get-Content $archivo -Raw -Encoding UTF8 | ConvertFrom-Json
  if ($uso.failed -or -not $uso.completed) { return "ninguno" }
  return $uso.model
}

Set-Location "$env:LOCALAPPDATA\hermes\profiles\prueba-mda\workspace"

Write-Host "Chequeo previo: una llamada corta al modelo bueno..."
$usoChequeo = "$salidas\chequeo-$fecha-uso.json"
$inicio = Get-Date
& $hermes -p prueba-mda -z "Responde solo: ok" --usage-file $usoChequeo 2>&1 | Out-Null
$segundos = [math]::Round(((Get-Date) - $inicio).TotalSeconds)
$modelo = Get-ModeloUsado $usoChequeo
if (($buenos -notcontains $modelo) -or ($segundos -gt $tope)) {
  Write-Host "NO ARRANCA: contestó $modelo en $segundos s. Google está saturado; intentar más tarde."
  exit 1
}
Write-Host "Bien: contestó $modelo en $segundos s. Empieza la prueba."

& "$repo\3-actualizar-grillo.ps1"

$inicio = Get-Date
$usoPrueba = "$salidas\ordenar-$fecha-uso.json"
$respuesta = & $hermes -p prueba-mda -z "Ordená mis tareas de Notion para hoy." --usage-file $usoPrueba 2>&1
$minutos = [math]::Round(((Get-Date) - $inicio).TotalMinutes, 1)
$modelo = Get-ModeloUsado $usoPrueba
$respuesta | Out-File -Encoding utf8 "$salidas\ordenar-$fecha.txt"
if ($buenos -contains $modelo) { Write-Host "VALE: la respuesta la escribió $modelo." }
else { Write-Host "NO VALE: la respuesta la escribió $modelo. No repetir hoy." }
Write-Host "Listo en $minutos min. Respuesta: $salidas\ordenar-$fecha.txt"
