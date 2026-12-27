<#
.SYNOPSIS
Installs the 12 active Roblox skills and only each skill's linked lazy references.
.PARAMETER Target
Destination skills directory.
.PARAMETER Force
Overwrite installed skill directories and shared files.
#>
param(
    [string]$Target = (Join-Path $HOME ".config/opencode/skills"),
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
$Python = Get-Command py -ErrorAction SilentlyContinue
if (-not $Python) { $Python = Get-Command python -ErrorAction SilentlyContinue }
if (-not $Python) { throw "Python is required to install the catalog-selected skills." }

$Arguments = @((Join-Path $Root "scripts/install_skill_pack.py"), "--target", $Target)
if ($Force) { $Arguments += "--force" }
& $Python.Source @Arguments
if ($LASTEXITCODE -ne 0) { throw "Skill installation failed with exit code $LASTEXITCODE" }
