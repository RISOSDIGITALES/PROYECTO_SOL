# Muestra en vivo, en español, qué está haciendo Grillo (llamadas al modelo, herramientas, cambios de modelo).
# Solo lee el registro de Hermes; se corta con Ctrl+C.
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$log = "$env:LOCALAPPDATA\hermes\profiles\prueba-mda\logs\agent.log"
Write-Host "Mirando a Grillo en vivo (Ctrl+C para cerrar)..." -ForegroundColor Cyan
Get-Content $log -Tail 40 -Wait | ForEach-Object {
  $l = $_
  if ($l -notmatch "^\d{4}-\d{2}-\d{2} ") { return }
  $hora = if ($l.Length -ge 19) { $l.Substring(11, 8) } else { "" }
  if ($l -match "API call #(\d+): model=(\S+).* in=(\d+).*latency=([\d\.]+)s") {
    Write-Host "$hora  Llamada $($Matches[1]) al modelo $($Matches[2]): leyó $($Matches[3]) tokens, tardó $([math]::Round([double]$Matches[4])) s" -ForegroundColor Green
  } elseif ($l -match "tool (\S+) completed \(([\d\.]+)s, (\d+) chars\)") {
    Write-Host "$hora    usó $($Matches[1]) ($($Matches[3]) caracteres)" -ForegroundColor Gray
  } elseif ($l -match "Fallback activated: (\S+) . (\S+)") {
    Write-Host "$hora  Cambió de modelo: $($Matches[1]) -> $($Matches[2])" -ForegroundColor Yellow
  } elseif ($l -match "Retrying API call in ([\d\.]+)s") {
    Write-Host "$hora  Google ocupado: reintenta en $([math]::Round([double]$Matches[1])) s" -ForegroundColor Yellow
  } elseif ($l -match "(\b429\b|too_many_requests|RESOURCE_EXHAUSTED|quota exceeded)") {
    Write-Host "$hora  Tope de la cuota gratis alcanzado" -ForegroundColor Red
  }
}
