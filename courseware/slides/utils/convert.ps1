<#
.SYNOPSIS
    Host wrapper for Windows (PowerShell 7+).

.DESCRIPTION
    Builds the slide-toolchain Docker image (if needed) and runs it against
    the slides directory, converting md\*.md into pptx\ and pdf\ (plus a merged
    all-modules PDF).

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

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SlidesDir = (Resolve-Path (Join-Path $ScriptDir '..')).Path
# Diagrams embedded in the decks live beside slides/ (courseware/diagrams).
$DiagramsDir = (Resolve-Path (Join-Path $SlidesDir '..\diagrams')).Path
$Image     = 'aidlc-slides:latest'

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

Write-Host "==> Converting slides in: $SlidesDir"
# Docker Desktop accepts the native Windows path and shares it into its Linux VM.
# courseware/diagrams is mounted at /diagrams so the decks' ../../diagrams/... image
# paths (resolved from /work/md) point at it.
docker run --rm -v "${SlidesDir}:/work" -v "${DiagramsDir}:/diagrams:ro" -e SLIDES_DIR=/work $Image
if ($LASTEXITCODE -ne 0) { throw "Conversion failed (exit $LASTEXITCODE)." }

Write-Host "==> Finished. Outputs are in:"
Write-Host "      $SlidesDir\pptx"
Write-Host "      $SlidesDir\pdf"
