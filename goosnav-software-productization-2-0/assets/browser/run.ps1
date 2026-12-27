$ErrorActionPreference = "Stop"
$page = Join-Path $PSScriptRoot "Open.html"
if (-not (Test-Path -LiteralPath $page -PathType Leaf)) {
    throw "Extract the full download and open Open.html in your browser."
}
Invoke-Item -LiteralPath $page
