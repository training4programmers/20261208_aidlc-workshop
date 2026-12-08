#!/usr/bin/env bash
#
# convert.sh — host wrapper for macOS / Linux.
#
# Builds the outline-toolchain Docker image (if needed) and runs it against
# the outline directory, converting md/*.md into pdf/*.pdf.
#
# Usage:
#   ./convert.sh                 # build image + convert
#   ./convert.sh --no-build      # skip the image build, just convert
#
# Requires Docker (Docker Desktop on macOS; Docker Desktop or Docker Engine on
# Linux), installed and running.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTLINE_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
IMAGE="aidlc-outline:latest"

# Git Bash on Windows: stop MSYS from rewriting container paths like /work into
# C:/Program Files/Git/work, and hand Docker a native C:/... host path instead.
if command -v cygpath >/dev/null 2>&1; then
    export MSYS_NO_PATHCONV=1
    OUTLINE_DIR="$(cygpath -m "$OUTLINE_DIR")"
fi

if ! command -v docker >/dev/null 2>&1; then
    echo "ERROR: 'docker' not found on PATH. Install Docker Desktop: https://www.docker.com/products/docker-desktop/" >&2
    exit 1
fi
if ! docker info >/dev/null 2>&1; then
    echo "ERROR: Docker is installed but not running. Start Docker Desktop, wait for it to finish starting, then re-run." >&2
    exit 1
fi

if [ "${1:-}" != "--no-build" ]; then
    echo "==> Building image '$IMAGE' with Docker"
    docker build -t "$IMAGE" "$SCRIPT_DIR"
fi

echo "==> Converting outline in: $OUTLINE_DIR"
# NOTE: on an SELinux-enforcing Linux host, append ':Z' to the volume, i.e.
#   -v "$OUTLINE_DIR":/work:Z
# With Docker Desktop (macOS/Windows) the plain form is correct.
docker run --rm \
    -v "$OUTLINE_DIR":/work \
    -e OUTLINE_DIR=/work \
    "$IMAGE"

echo "==> Finished. Output is in:"
echo "      $OUTLINE_DIR/pdf"
