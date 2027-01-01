param([ValidateSet("User", "Repo")][string]$Scope = "User", [string]$RepoPath = "")
$ErrorActionPreference = "Stop"
$SkillName = "goosnav-ai-ugc"
$SourceDir = [IO.Path]::GetFullPath((Split-Path -Parent $MyInvocation.MyCommand.Path))

function Copy-Skill([string]$Root) {
    $Destination = [IO.Path]::GetFullPath((Join-Path $Root $SkillName))
    $Prefix = $SourceDir.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
    if ($Destination -eq $SourceDir -or $Destination.StartsWith($Prefix, [StringComparison]::OrdinalIgnoreCase)) { throw "Refusing a destination inside the source skill" }
    # Keep local credentials, production files and private media out of the install.
    $Files = @(
        "SKILL.md", "agents/openai.yaml", "install.sh", "install.command", "install.ps1",
        "assets/after-you.blend",
        "assets/after-you.mp4",
        "assets/after-you.txt",
        "assets/doorframe.json",
        "assets/over.json",
        "assets/pockets.json",
        "assets/turn.json",
        "references/casting.md",
        "references/directions.md",
        "references/finishing.md",
        "references/matching.md",
        "references/models.md",
        "references/motion.md",
        "references/performance.md",
        "references/presenter.md",
        "references/production.md",
        "references/source-study.md",
        "references/studio.md",
        "references/writing.md",
        "scripts/cues.py",
        "scripts/eleven.py",
        "scripts/finish.py",
        "scripts/mix.py",
        "scripts/muse.py",
        "scripts/omni.py",
        "scripts/review.py",
        "scripts/take.py",
        "scripts/test_cues.py",
        "scripts/test_eleven.py",
        "scripts/test_finish.py",
        "scripts/test_mix.py",
        "scripts/test_muse.py",
        "scripts/test_omni.py",
        "scripts/test_review.py",
        "scripts/test_take.py",
        "scripts/validate_skill.py",
        "scripts/video_request.py"
    )
    New-Item -ItemType Directory -Force -Path $Root | Out-Null
    $Staging = Join-Path $Root (".$SkillName.tmp." + [Guid]::NewGuid())
    New-Item -ItemType Directory -Path $Staging | Out-Null
    try {
        foreach ($Folder in "assets", "agents", "references", "scripts") {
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
