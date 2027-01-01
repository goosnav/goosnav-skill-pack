param([ValidateSet("User", "Repo")][string]$Scope = "User", [string]$RepoPath = "")
$ErrorActionPreference = "Stop"
$SkillName = "casanova"
$SourceDir = [IO.Path]::GetFullPath($PSScriptRoot)
$Files = @(
    "SKILL.md", "agents/openai.yaml", "install.sh", "install.command", "install.ps1",
    "references/voice.md", "references/threads.md", "scripts/validate_skill.py"
)

$Base = if ($Scope -eq "User") { $HOME } else { $RepoPath }
if ([string]::IsNullOrWhiteSpace($Base) -or -not (Test-Path -LiteralPath $Base -PathType Container)) {
    throw "A valid user home or existing repository directory is required"
}
$Base = [IO.Path]::GetFullPath((Resolve-Path -LiteralPath $Base).ProviderPath)
if ($Base -eq [IO.Path]::GetPathRoot($Base)) { throw "Refusing filesystem root" }

function Test-SafeTarget([string]$Parent) {
    $Target = $Base
    foreach ($Part in $Parent, "skills", $SkillName) {
        $Target = Join-Path $Target $Part
        $Item = Get-Item -LiteralPath $Target -Force -ErrorAction SilentlyContinue
        if ($Item -and (-not $Item.PSIsContainer -or ($Item.Attributes -band [IO.FileAttributes]::ReparsePoint))) { return $false }
    }
    $Separator = [IO.Path]::DirectorySeparatorChar
    return ($Target -ne $SourceDir -and
            -not $Target.StartsWith($SourceDir + $Separator, [StringComparison]::OrdinalIgnoreCase) -and
            -not $SourceDir.StartsWith($Target + $Separator, [StringComparison]::OrdinalIgnoreCase))
}

if (-not (Test-SafeTarget ".agents")) { throw "Linked or overlapping destination" }
$Root = Join-Path $Base ".agents/skills"
$Destination = Join-Path $Root $SkillName
$Staging = Join-Path $Root (".$SkillName.tmp." + [Guid]::NewGuid())
[IO.Directory]::CreateDirectory($Staging) | Out-Null
try {
    foreach ($Folder in "agents", "references", "scripts") {
        $Directory = Get-Item -LiteralPath (Join-Path $SourceDir $Folder) -Force
        if ($Directory.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "Linked skill directory: $Folder" }
        [IO.Directory]::CreateDirectory((Join-Path $Staging $Folder)) | Out-Null
    }
    foreach ($File in $Files) {
        $Item = Get-Item -LiteralPath (Join-Path $SourceDir $File) -Force
        if ($Item.PSIsContainer -or ($Item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
            throw "Invalid or linked skill file: $File"
        }
        Copy-Item -LiteralPath $Item.FullName -Destination (Join-Path $Staging $File)
    }
    if (Test-Path -LiteralPath $Destination) { Remove-Item -LiteralPath $Destination -Recurse -Force }
    [IO.Directory]::Move($Staging, $Destination)
} finally {
    if (Test-Path -LiteralPath $Staging) { Remove-Item -LiteralPath $Staging -Recurse -Force }
}
Write-Host "Installed: $Destination"

foreach ($Parent in ".codex", ".claude") {
    $Legacy = Join-Path $Base "$Parent/skills/$SkillName"
    if ((Test-SafeTarget $Parent) -and (Test-Path -LiteralPath $Legacy -PathType Container)) {
        Remove-Item -LiteralPath $Legacy -Recurse -Force
        Write-Host "Removed same-name legacy copy: $Legacy"
    }
}
