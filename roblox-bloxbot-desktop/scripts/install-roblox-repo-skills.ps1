param(
  [Parameter(Mandatory=$true)][string]$BloxBotHome,
  [string]$SkillsRef = "feat/bloxbot-desktop-diagnostics-and-repo-bridge",
  [string]$ScultaRef = "feat/sculta-skills-library-overhaul"
)
$ErrorActionPreference = "Stop"
$BloxBotHome = [IO.Path]::GetFullPath([Environment]::ExpandEnvironmentVariables($BloxBotHome.Trim('"')))
$roots = @(
  (Join-Path $BloxBotHome ".opencode\skills"),
  (Join-Path $BloxBotHome ".opencode\config\opencode\skills")
)
foreach ($root in $roots) { New-Item -ItemType Directory -Path $root -Force | Out-Null }

$temp = Join-Path $env:TEMP ("BloxBot-Skill-Sync-" + [Guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $temp -Force | Out-Null
$log = New-Object System.Collections.Generic.List[string]
$installed = 0
$skipped = 0

function Install-SkillFolder([string]$Source, [string]$SkillId, [string]$LicensePath) {
  if (!(Test-Path -LiteralPath (Join-Path $Source "SKILL.md"))) { return }
  foreach ($root in $roots) {
    $destination = Join-Path $root $SkillId
    if (Test-Path -LiteralPath $destination) {
      $script:skipped++
      $script:log.Add("SKIP existing: $SkillId -> $destination")
      continue
    }
    Copy-Item -LiteralPath $Source -Destination $destination -Recurse
    if ($LicensePath -and (Test-Path -LiteralPath $LicensePath)) {
      Copy-Item -LiteralPath $LicensePath -Destination (Join-Path $destination "SOURCE-LICENSE.txt")
    }
    $script:installed++
    $script:log.Add("INSTALLED: $SkillId -> $destination")
  }
}

function Download-Repo([string]$Name, [string]$Url) {
  $zip = Join-Path $temp ($Name + ".zip")
  $extract = Join-Path $temp $Name
  Invoke-WebRequest -Uri $Url -OutFile $zip -UseBasicParsing
  Expand-Archive -LiteralPath $zip -DestinationPath $extract -Force
  $folder = Get-ChildItem -LiteralPath $extract -Directory | Select-Object -First 1
  if (!$folder) { throw "No repository folder found in archive: $Name" }
  return $folder.FullName
}

try {
  [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

  $skillsRepo = Download-Repo "roblox-studio-pro-skills" ("https://codeload.github.com/NexusDigitalStudioPK/roblox-studio-pro-skills/zip/refs/heads/" + $SkillsRef)
  $growthRepo = Download-Repo "roblox-growth-intelligence-agent" "https://codeload.github.com/NexusDigitalStudioPK/roblox-growth-intelligence-agent/zip/refs/heads/main"
  $scultaRepo = Download-Repo "sculta" ("https://codeload.github.com/NexusDigitalStudioPK/sculta/zip/refs/heads/" + $ScultaRef)

  # The defaults use the current BloxBot support PR branch and Sculta skill-library PR branch. They are downloaded as source only; no PR is merged. Override the refs to use main if preferred.
  # Main skill repository: copy only top-level folders that actually contain SKILL.md.
  foreach ($dir in Get-ChildItem -LiteralPath $skillsRepo -Directory) {
    if (Test-Path -LiteralPath (Join-Path $dir.FullName "SKILL.md")) {
      Install-SkillFolder $dir.FullName $dir.Name $null
    }
  }

  # Dedicated growth repository includes tools, references, templates and its MIT license.
  if (Test-Path -LiteralPath (Join-Path $growthRepo "SKILL.md")) {
    Install-SkillFolder $growthRepo "roblox-growth-intelligence-agent" (Join-Path $growthRepo "LICENSE")
  }

  # Sculta root skill and its five specialist skills. Preserve the repository's GPL-3.0 license.
  $scultaLicense = Join-Path $scultaRepo "LICENSE"
  $scultaRootSkill = Join-Path $temp "sculta-root-skill"
  New-Item -ItemType Directory -Path $scultaRootSkill -Force | Out-Null
  Copy-Item -LiteralPath (Join-Path $scultaRepo "SKILL.md") -Destination (Join-Path $scultaRootSkill "SKILL.md")
  Install-SkillFolder $scultaRootSkill "sculta" $scultaLicense

  $scultaSkills = Join-Path $scultaRepo "skills"
  if (Test-Path -LiteralPath $scultaSkills) {
    foreach ($dir in Get-ChildItem -LiteralPath $scultaSkills -Directory) {
      if (Test-Path -LiteralPath (Join-Path $dir.FullName "SKILL.md")) {
        Install-SkillFolder $dir.FullName $dir.Name $scultaLicense
      }
    }
  }

  $log.Add("")
  $log.Add("Installed folder copies: $installed")
  $log.Add("Existing folders preserved/skipped: $skipped")
  $log.Add("No existing skill folder was overwritten.")
  $log.Add("Restart BloxBot so OpenCode reloads its skill catalogue.")
  $report = Join-Path $BloxBotHome "BLOXBOT-REPO-SKILL-SYNC.txt"
  $log | Set-Content -LiteralPath $report -Encoding UTF8
  Write-Host ($log -join [Environment]::NewLine)
  Write-Host ""
  Write-Host "Report: $report" -ForegroundColor Green
}
finally {
  Remove-Item -LiteralPath $temp -Recurse -Force -ErrorAction SilentlyContinue
}
