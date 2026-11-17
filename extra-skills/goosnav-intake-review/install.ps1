param(
    [ValidateSet("User", "Repo")][string]$Scope = "User",
    [string]$RepoPath = ""
)
$ErrorActionPreference = "Stop"
$SkillName = "goosnav-intake-review"
$Python = Get-Command python3 -ErrorAction SilentlyContinue
if (-not $Python) { $Python = Get-Command python -ErrorAction Stop }
$Installer = Join-Path $PSScriptRoot "scripts/install_skill.py"
if ($Scope -eq "Repo") {
    if ([string]::IsNullOrWhiteSpace($RepoPath)) { throw "-RepoPath is required for Repo scope" }
    & $Python.Source $Installer --repo $RepoPath
} else {
    & $Python.Source $Installer --user
}
exit $LASTEXITCODE
