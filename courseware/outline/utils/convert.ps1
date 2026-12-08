<#
.SYNOPSIS
    Host wrapper for Windows (PowerShell 7+).

.DESCRIPTION
    Builds the outline-toolchain Docker image (if needed) and runs it against
    the outline directory, converting md\*.md into pdf\*.pdf.

.PARAMETER NoBuild
    Skip the image build and just run the conversion.

.EXAMPLE
    .\convert.ps1
    .\convert.ps1 -NoBuild

.NOTES
    Requires Docker Desktop, installed and running.
#>
param(
    [switch]$NoBuild
)

$ErrorActionPreference = 'Stop'

$ScriptDir  = Split-Path -Parent $MyInvocation.MyCommand.Path
$OutlineDir = (Resolve-Path (Join-Path $ScriptDir '..')).Path
$Image      = 'aidlc-outline:latest'

if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    throw "'docker' not found on PATH. Install Docker Desktop: https://www.docker.com/products/docker-desktop/"
}
docker info *> $null
if ($LASTEXITCODE -ne 0) {
    throw "Docker is installed but not running. Start Docker Desktop, wait for it to finish starting, then re-run."
}

if (-not $NoBuild) {
    Write-Host "==> Building image '$Image' with Docker"
    docker build -t $Image $ScriptDir
    if ($LASTEXITCODE -ne 0) { throw "Image build failed (exit $LASTEXITCODE)." }
}

Write-Host "==> Converting outline in: $OutlineDir"
# Docker Desktop accepts the native Windows path and shares it into its Linux VM.
docker run --rm -v "${OutlineDir}:/work" -e OUTLINE_DIR=/work $Image
if ($LASTEXITCODE -ne 0) { throw "Conversion failed (exit $LASTEXITCODE)." }

Write-Host "==> Finished. Output is in:"
Write-Host "      $OutlineDir\pdf"
