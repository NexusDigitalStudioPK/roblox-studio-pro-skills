<#
.SYNOPSIS
Installs the Roblox Studio Pro Skills pack into an agent skills directory.

.DESCRIPTION
Reads manifest.json and copies every skill folder, the shared execution
contract, shared scripts/references/docs and the manifest into the target.

.PARAMETER Target
Destination skills directory. Defaults to ~/.config/opencode/skills.

.PARAMETER Force
Overwrite skill folders that already exist in the target.

.EXAMPLE
./install.ps1
./install.ps1 -Target "$HOME/.config/opencode/skills" -Force
#>
param(
    [string]$Target = (Join-Path $HOME ".config/opencode/skills"),
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot

if (-not (Test-Path (Join-Path $Root "manifest.json"))) {
    throw "manifest.json not found. Run this script from a full repository checkout."
}

$manifest = Get-Content (Join-Path $Root "manifest.json") -Raw | ConvertFrom-Json
New-Item -ItemType Directory -Force -Path $Target | Out-Null

$copied = 0
$skipped = 0
foreach ($skill in $manifest.skills) {
    $source = Join-Path $Root $skill.path
    $destination = Join-Path $Target $skill.path
    if (-not (Test-Path $source)) {
        Write-Warning "Missing skill folder: $($skill.path)"
        continue
    }
    if ((Test-Path $destination) -and -not $Force) {
        Write-Warning "Skipping existing $($skill.path) (use -Force to overwrite)"
        $skipped++
        continue
    }
    if (Test-Path $destination) { Remove-Item $destination -Recurse -Force }
    Copy-Item $source $destination -Recurse
    $copied++
}

foreach ($shared in @("AGENT_EXECUTION_CONTRACT.md", "manifest.json", "scripts", "references", "docs")) {
    $source = Join-Path $Root $shared
    if (-not (Test-Path $source)) { continue }
    $destination = Join-Path $Target $shared
    if (Test-Path $destination) { Remove-Item $destination -Recurse -Force }
    Copy-Item $source $destination -Recurse
}

Write-Host "Installed $copied skill(s), skipped $skipped, into: $Target"
Write-Host "Shared files installed: AGENT_EXECUTION_CONTRACT.md, manifest.json, scripts/, references/, docs/ (where present)"
