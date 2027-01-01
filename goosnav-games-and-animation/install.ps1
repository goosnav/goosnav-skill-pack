param([ValidateSet("User", "Repo")][string]$Scope = "User", [string]$RepoPath = "")
$ErrorActionPreference = "Stop"
$SkillName = "goosnav-games-and-animation"
$SourceDir = [IO.Path]::GetFullPath((Split-Path -Parent $MyInvocation.MyCommand.Path))

function Copy-Skill([string]$Root) {
    $Destination = [IO.Path]::GetFullPath((Join-Path $Root $SkillName))
    $Prefix = $SourceDir.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
    if ($Destination -eq $SourceDir -or $Destination.StartsWith($Prefix, [StringComparison]::OrdinalIgnoreCase)) { throw "Refusing a destination inside the source skill" }
    # Only the named local files belong in the skill. Skip neighboring projects and demos.
    $Files = @(
        "SKILL.md", "agents/openai.yaml", "install.sh", "install.command", "install.ps1",
        "references/project-guide.md", "references/dependency-review.md", "references/prop-animation.md",
        "references/rendering.md", "references/worked-examples.md", "scripts/validate_skill.py"
    )
    New-Item -ItemType Directory -Force -Path $Root | Out-Null
    $Staging = Join-Path $Root (".$SkillName.tmp." + [Guid]::NewGuid())
    New-Item -ItemType Directory -Path $Staging | Out-Null
    try {
        foreach ($Folder in "agents", "references", "scripts") {
            $Directory = Get-Item -LiteralPath (Join-Path $SourceDir $Folder) -Force
            if ($Directory.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "Linked skill directory: $Folder" }
            New-Item -ItemType Directory -Path (Join-Path $Staging $Folder) | Out-Null
        }
        foreach ($File in $Files) {
            $Item = Get-Item -LiteralPath (Join-Path $SourceDir $File) -Force
            if ($Item.PSIsContainer -or ($Item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
                throw "Invalid or linked skill file: $File"
            }
            Copy-Item -LiteralPath $Item.FullName -Destination (Join-Path $Staging $File)
        }
        if (Test-Path -LiteralPath $Destination) { Remove-Item -LiteralPath $Destination -Recurse -Force }
        Move-Item -LiteralPath $Staging -Destination $Destination
    } finally { if (Test-Path -LiteralPath $Staging) { Remove-Item -LiteralPath $Staging -Recurse -Force } }
    Write-Host "Installed: $Destination"
}

function Remove-Legacy([string]$Root) {
    $Destination = [IO.Path]::GetFullPath((Join-Path $Root $SkillName))
    if (-not (Test-Path -LiteralPath $Destination)) { return }
    if ($Destination -eq $SourceDir) { Write-Host "Retained active source: $Destination"; return }
    Remove-Item -LiteralPath $Destination -Recurse -Force
    Write-Host "Removed same-name legacy copy: $Destination"
}

if ($Scope -eq "User") {
    if ([string]::IsNullOrWhiteSpace($HOME) -or -not (Test-Path -LiteralPath $HOME -PathType Container)) { throw "A valid user home is required" }
    $Root = Join-Path $HOME ".agents\skills"
} else {
    if ([string]::IsNullOrWhiteSpace($RepoPath) -or -not (Test-Path -LiteralPath $RepoPath -PathType Container)) { throw "-RepoPath must be an existing directory" }
    $Resolved = [IO.Path]::GetFullPath((Resolve-Path -LiteralPath $RepoPath).Path)
    if ($Resolved -eq [IO.Path]::GetPathRoot($Resolved)) { throw "Refusing filesystem root" }
    $Root = Join-Path $Resolved ".agents\skills"
}
Copy-Skill $Root
$Base = if ($Scope -eq "User") { $HOME } else { $Resolved }
Remove-Legacy (Join-Path $Base ".codex\skills")
Remove-Legacy (Join-Path $Base ".claude\skills")
