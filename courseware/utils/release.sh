#!/usr/bin/env bash
set -euo pipefail

# Build the class zip from the committed `main` of this repository: every file except the paths that
# courseware/utils/release-exclude.txt lists (the files that build, check, or deploy the course), laid
# out by build_site.py: courseware/'s contents at the zip's root, and the course's Markdown pages
# replaced by HTML pages that a browser opens offline, starting at index.html. The stage folders keep
# their Markdown.
# Students and the instructor extract it to $HOME\aidlc-class. Its files sit at the zip's root, with no
# folder around them, so the folder you extract to is the class folder.
#
# Usage:
#   bash courseware/utils/release.sh <output.zip>
#
# deploy.sh calls it and publishes the zip as the class repo's release.

[ $# -eq 1 ] || { echo "Usage: release.sh <output.zip>" >&2; exit 1; }
for tool in git uv; do command -v "$tool" >/dev/null || { echo "release: missing tool: $tool" >&2; exit 1; }; done
SRC=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)
out_dir=$(cd -- "$(dirname -- "$1")" && pwd)
out="$out_dir/$(basename -- "$1")"

pathspecs=(.)
while IFS= read -r line || [ -n "$line" ]; do
  line=${line%$'\r'}
  case "$line" in '' | '#'*) continue ;; esac
  pathspecs+=(":(exclude,literal)$line")
done < <(git -C "$SRC" show main:courseware/utils/release-exclude.txt)
[ ${#pathspecs[@]} -gt 1 ] || { echo "release: release-exclude.txt on main lists no paths" >&2; exit 1; }

# The files as committed (LF), whatever this machine's line-ending settings, the way GitHub serves its
# own zips.
git -C "$SRC" -c core.autocrlf=false -c core.eol=lf archive --format=zip -o "$out" main -- "${pathspecs[@]}"

# The course pages as HTML, made by build_site.py as committed on main, like the exclude list above.
sha=$(git -C "$SRC" rev-parse --short main)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git -C "$SRC" show main:courseware/utils/build_site.py >"$work/build_site.py"
uv run --quiet --script "$work/build_site.py" "$out" --source "main at $sha"
echo "$out: main at $sha, $(du -h "$out" | cut -f1)"
