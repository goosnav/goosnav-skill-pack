param(
    [ValidateSet("User", "Repo")]
    [string]$Scope = "User",
    [string]$RepoPath = ""
)

$ErrorActionPreference = "Stop"
$PackRoot = [System.IO.Path]::GetFullPath((Split-Path -Parent $MyInvocation.MyCommand.Path))

if ($Scope -eq "Repo") {
    if ([string]::IsNullOrWhiteSpace($RepoPath) -or -not (Test-Path -LiteralPath $RepoPath -PathType Container)) {
        throw "-RepoPath must name an existing repository directory when -Scope Repo"
    }
    $ResolvedRepo = [System.IO.Path]::GetFullPath((Resolve-Path -LiteralPath $RepoPath).Path)
    if ($ResolvedRepo -eq [System.IO.Path]::GetPathRoot($ResolvedRepo)) {
        throw "Refusing to install into a filesystem root"
    }
}

$Installers = @(Get-ChildItem -LiteralPath $PackRoot -Directory | ForEach-Object {
    $ShellInstaller = Join-Path $_.FullName "install.sh"
    if (Test-Path -LiteralPath $ShellInstaller -PathType Leaf) {
        $Candidate = Join-Path $_.FullName "install.ps1"
        if (-not (Test-Path -LiteralPath $Candidate -PathType Leaf)) { throw "Missing PowerShell installer beside $ShellInstaller" }
        Get-Item -LiteralPath $Candidate
    }
} | Sort-Object FullName)

if ($Installers.Count -eq 0) { throw "No primary skill directories containing install.ps1 were found" }

foreach ($Installer in $Installers) {
    $SkillDir = [System.IO.Path]::GetFullPath($Installer.Directory.FullName)
    $SkillName = Split-Path -Leaf $SkillDir
    if ($Scope -eq "Repo") {
        $Destination = [System.IO.Path]::GetFullPath((Join-Path $ResolvedRepo ".agents\skills\$SkillName"))
        $Prefix = $SkillDir.TrimEnd([System.IO.Path]::DirectorySeparatorChar) + [System.IO.Path]::DirectorySeparatorChar
        if ($Destination -eq $SkillDir -or $Destination.StartsWith($Prefix, [System.StringComparison]::OrdinalIgnoreCase)) {
            throw "Refusing to treat source skill as its installed destination: $SkillName"
        }
    }
    Write-Host "Installing $SkillName"
    if ($Scope -eq "User") {
        & $Installer.FullName -Scope User
    } else {
        & $Installer.FullName -Scope Repo -RepoPath $ResolvedRepo
    }
}

# Retire the matching previous pack copy without deleting it or touching custom installs.
function Get-SkillInventory([string]$Path) {
    foreach ($File in Get-ChildItem -LiteralPath $Path -Recurse -Force) {
        if ($File.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "Linked legacy content" }
        $Relative = $File.FullName.Substring($Path.Length)
        if ($File.PSIsContainer) { "directory $Relative" }
        else { "$((Get-FileHash -LiteralPath $File.FullName).Hash) $Relative" }
    }
}

function Move-RetiredSkill([string]$Base, [string]$Name, [string]$Replacement) {
    $Agents = Join-Path $Base ".agents"
    $Skills = Join-Path $Agents "skills"
    $Archive = Join-Path $Agents "archive"
    $Old = Join-Path $Skills $Name
    if (-not (Test-Path -LiteralPath $Old -PathType Container)) { return }
    $Reference = Join-Path $PackRoot "archive/$Name"
    $Backup = Join-Path $Archive $Name
    try {
        foreach ($Path in @($Agents, $Skills, $Archive, $Old, $Reference)) {
            if ((Test-Path -LiteralPath $Path) -and ((Get-Item -Force -LiteralPath $Path).Attributes -band [IO.FileAttributes]::ReparsePoint)) {
                throw "Linked directory"
            }
        }
        if (-not (Test-Path -LiteralPath (Join-Path $Skills "$Replacement/SKILL.md") -PathType Leaf)) { throw "Replacement unavailable" }
        if (-not (Test-Path -LiteralPath (Join-Path $Reference "SKILL.md") -PathType Leaf)) { throw "Archive source unavailable" }
        if (Test-Path -LiteralPath $Backup) { throw "Existing archive" }
        $Expected = @(Get-SkillInventory $Reference)
        $Current = @(Get-SkillInventory $Old)
        if (-not $Expected.Count -or (Compare-Object $Expected $Current -CaseSensitive)) {
            throw "Directory differs from the archived copy"
        }
        New-Item -ItemType Directory -Path $Archive -Force | Out-Null
        [IO.Directory]::Move($Old, $Backup)
        Write-Host "Archived retired skill: $Backup"
    } catch {
        Write-Warning "Retained $Old. Use $Replacement for new work. $_"
    }
}

$Base = if ($Scope -eq "Repo") { $ResolvedRepo } else { $HOME }
Move-RetiredSkill $Base "goosnav-software-productization" "goosnav-software-productization-2-0"
Move-RetiredSkill $Base "goosnav-fieldwork" "goosnav-labs-webdesign"

Write-Host "Installed $($Installers.Count) primary Goosnav skills. Supplemental skills under extra-skills are opt-in."
