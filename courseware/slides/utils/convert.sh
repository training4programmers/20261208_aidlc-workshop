#!/usr/bin/env bash
#
# convert.sh — host wrapper for macOS / Linux.
#
# Builds the slide-toolchain Docker image (if needed) and runs it against
# the slides directory, converting md/*.md into pptx/ and pdf/ (plus a merged
# all-modules PDF).
#
# Usage:
#   ./convert.sh                 # build image + convert everything
#   ./convert.sh --no-build      # skip the image build, just convert
#
# Requires Docker (Docker Desktop on macOS; Docker Desktop or Docker Engine on
# Linux), installed and running.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SLIDES_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
# Diagrams embedded in the decks live beside slides/ (courseware/diagrams).
DIAGRAMS_DIR="$(cd "$SLIDES_DIR/../diagrams" && pwd)"
IMAGE="aidlc-slides:latest"

# Git Bash on Windows: stop MSYS from rewriting container paths like /work into
# C:/Program Files/Git/work, and hand Docker native C:/... host paths instead.
if command -v cygpath >/dev/null 2>&1; then
    export MSYS_NO_PATHCONV=1
    SLIDES_DIR="$(cygpath -m "$SLIDES_DIR")"
    DIAGRAMS_DIR="$(cygpath -m "$DIAGRAMS_DIR")"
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

echo "==> Converting slides in: $SLIDES_DIR"
# NOTE: on an SELinux-enforcing Linux host, append ':Z' to the volume, i.e.
#   -v "$SLIDES_DIR":/work:Z   (and likewise for the diagrams volume)
# With Docker Desktop (macOS/Windows) the plain form is correct.
# courseware/diagrams is mounted at /diagrams so the decks' ../../diagrams/...
# image paths (resolved from /work/md) point at it.
docker run --rm \
    -v "$SLIDES_DIR":/work \
    -v "$DIAGRAMS_DIR":/diagrams:ro \
    -e SLIDES_DIR=/work \
    "$IMAGE"

echo "==> Finished. Outputs are in:"
echo "      $SLIDES_DIR/pptx"
echo "      $SLIDES_DIR/pdf"
