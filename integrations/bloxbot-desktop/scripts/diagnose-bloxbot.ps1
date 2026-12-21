param(
  [Parameter(Mandatory=$true)][string]$ExePath,
  [int]$WaitSeconds = 18
)
$ErrorActionPreference = "Continue"
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$reportDir = Join-Path $env:USERPROFILE "Desktop\BloxBot-Diagnostic-$stamp"
New-Item -ItemType Directory -Path $reportDir -Force | Out-Null
$report = Join-Path $reportDir "diagnostic.txt"
$electronLog = Join-Path $reportDir "electron.log"
function Add-Report([string]$Text) { Add-Content -LiteralPath $report -Value $Text -Encoding UTF8 }

$ExePath = [Environment]::ExpandEnvironmentVariables($ExePath.Trim('"'))
if (Test-Path -LiteralPath $ExePath -PathType Container) { $ExePath = Join-Path $ExePath "BloxBot.exe" }
$ExePath = [IO.Path]::GetFullPath($ExePath)
$installDir = Split-Path -Parent $ExePath
$resourcesDir = Join-Path $installDir "resources"

Add-Report "BLOXBOT STARTUP DIAGNOSTIC"
Add-Report "Generated: $(Get-Date -Format o)"
Add-Report "Computer: $env:COMPUTERNAME"
Add-Report "Windows: $([Environment]::OSVersion.VersionString)"
Add-Report "PowerShell: $($PSVersionTable.PSVersion)"
Add-Report "Executable: $ExePath"
Add-Report ""

if (!(Test-Path -LiteralPath $ExePath -PathType Leaf)) {
  Add-Report "RESULT: executable not found."
  Write-Host "BloxBot.exe not found. Report: $report" -ForegroundColor Red
  exit 2
}
$exe = Get-Item -LiteralPath $ExePath
$hash = Get-FileHash -LiteralPath $ExePath -Algorithm SHA256
Add-Report "EXE size: $($exe.Length)"
Add-Report "EXE modified UTC: $($exe.LastWriteTimeUtc.ToString('o'))"
Add-Report "EXE SHA256: $($hash.Hash)"
Add-Report "EXE version: $($exe.VersionInfo.FileVersion)"
Add-Report "EXE product: $($exe.VersionInfo.ProductVersion)"
Add-Report ""

$checks = @(
  @{ Name = "resources/app.asar"; Path = (Join-Path $resourcesDir "app.asar") },
  @{ Name = "resources/skills"; Path = (Join-Path $resourcesDir "skills") },
  @{ Name = "resources/engines/vfx-mcp.mjs"; Path = (Join-Path $resourcesDir "engines\vfx-mcp.mjs") },
  @{ Name = "resources/engines/sfx-mcp.mjs"; Path = (Join-Path $resourcesDir "engines\sfx-mcp.mjs") }
)
Add-Report "PACKAGE FILE CHECKS"
foreach ($check in $checks) {
  $exists = Test-Path -LiteralPath $check.Path
  Add-Report ("{0}: {1}" -f $check.Name, $(if ($exists) { "PRESENT" } else { "MISSING" }))
}
Add-Report ""

$existing = @(Get-Process -Name "BloxBot" -ErrorAction SilentlyContinue)
Add-Report "PRE-EXISTING BLOXBOT PROCESSES: $($existing.Count)"
foreach ($proc in $existing) {
  try { Add-Report ("PID={0}; WindowHandle={1}; StartTime={2}; Path={3}" -f $proc.Id, $proc.MainWindowHandle, $proc.StartTime, $proc.Path) }
  catch { Add-Report ("PID={0}; details unavailable: {1}" -f $proc.Id, $_.Exception.Message) }
}
Add-Report ""

if ($existing.Count -gt 0) {
  Add-Report "LAUNCH SKIPPED: an existing BloxBot process may hold the single-instance lock."
  Add-Report "No process was terminated. Save work before deciding whether to close it."
  Write-Host "A BloxBot process already exists. No second instance was started or killed." -ForegroundColor Yellow
} else {
  Add-Report "LAUNCH TEST"
  try {
    $args = '--enable-logging --v=1 --log-file="' + $electronLog + '"'
    $proc = Start-Process -FilePath $ExePath -ArgumentList $args -WorkingDirectory $installDir -PassThru
    Add-Report "Started PID: $($proc.Id)"
    Start-Sleep -Seconds $WaitSeconds
    $proc.Refresh()
    if ($proc.HasExited) {
      Add-Report "Process exited: YES"
      Add-Report "Exit code: $($proc.ExitCode)"
      Add-Report "Window handle: unavailable (process exited)"
    } else {
      Add-Report "Process exited: NO"
      Add-Report "Process responding: $($proc.Responding)"
      Add-Report "Main window handle: $($proc.MainWindowHandle)"
      Add-Report "Main window title: $($proc.MainWindowTitle)"
      if ($proc.MainWindowHandle -eq 0) { Add-Report "OBSERVATION: process remains alive without a visible main window." }
    }
  } catch { Add-Report "Start-Process error: $($_.Exception.Message)" }
}
Add-Report ""

if (Test-Path -LiteralPath $electronLog) {
  Add-Report "Electron log: $electronLog"
  Add-Report "Electron log size: $((Get-Item -LiteralPath $electronLog).Length)"
} else { Add-Report "Electron log: not created" }
Add-Report ""

Add-Report "RECENT WINDOWS APPLICATION EVENTS (last 10 minutes)"
try {
  $events = Get-WinEvent -FilterHashtable @{ LogName = "Application"; StartTime = (Get-Date).AddMinutes(-10) } -MaxEvents 80 -ErrorAction Stop |
    Where-Object { $_.ProviderName -match "Application Error|Windows Error Reporting|\.NET Runtime" -or $_.Message -match "BloxBot|Electron" } |
    Select-Object -First 12
  if ($events) {
    foreach ($event in $events) {
      $message = ($event.Message -replace '\r?\n',' ') -replace '\s{2,}',' '
      $line = "[" + $event.TimeCreated + "] " + $event.ProviderName + " EventID=" + $event.Id + " " + $message
      Add-Report $line
    }
  } else { Add-Report "No matching recent events found." }
} catch { Add-Report "Event log read unavailable: $($_.Exception.Message)" }
Add-Report ""
Add-Report "SAFETY: No user data was deleted, settings reset, processes terminated, or Windows security changed."
Add-Report "Send diagnostic.txt and electron.log back for analysis. Review personal paths before sharing."
Write-Host ""
Write-Host "Diagnostic finished. Report folder:" -ForegroundColor Green
Write-Host $reportDir
Write-Host "Send diagnostic.txt and electron.log back for analysis."
