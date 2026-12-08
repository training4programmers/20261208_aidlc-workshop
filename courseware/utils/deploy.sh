#!/usr/bin/env bash
set -euo pipefail

# Deploy the committed `main` of this repository to one delivery's class repo, CLASS_ORG/CLASS_REPO: the
# whole repository, plus the class zip (release.sh) as its release. After a new commit lands, the
# script starts its validations workflow.
#
# The activities and demos need no repo of their own: students and the instructor work in the stage
# folders (activities/*/{kiro,copilot}/end, demos/*/{kiro,copilot}/live) of the class zip.
#
# The class repo always holds exactly one commit, on main, with the message COMMIT_MESSAGE. A missing
# repo is created, an outdated one is replaced with a fresh single commit (force push), and one whose
# single commit already matches (same files, same message) is left alone. The commit is authored and
# committed under your own git identity (user.name / user.email) and carries no trailers.
#
# The release, tagged RELEASE_TAG on that commit, holds one asset, aidlc-class.zip. It's made again
# whenever the commit is, and also when it's missing. Any other release or tag is deleted, so the class
# repo holds one commit and one release.
#
# Usage:
#   CLASS_REPO=20261208_aidlc-workshop bash courseware/utils/deploy.sh
#
# Optional overrides, with defaults: CLASS_ORG=training4programmers, COMMIT_MESSAGE="initial commit",
# VISIBILITY=private (if the script creates the repo), RELEASE_TAG=class-files.

: "${CLASS_REPO:?Set CLASS_REPO to the class repo name for this delivery}"
CLASS_ORG=${CLASS_ORG:-training4programmers}
COMMIT_MESSAGE=${COMMIT_MESSAGE:-initial commit}
VISIBILITY=${VISIBILITY:-private}
RELEASE_TAG=${RELEASE_TAG:-class-files}
ZIP_NAME=aidlc-class.zip
SRC=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)

die() { echo "deploy: $*" >&2; exit 1; }

case "$VISIBILITY" in public | private) ;; *) die "VISIBILITY must be public or private" ;; esac
[ -n "$COMMIT_MESSAGE" ] || die "COMMIT_MESSAGE is empty"
for tool in git gh tar uv; do command -v "$tool" >/dev/null || die "missing tool: $tool"; done
gh auth status >/dev/null 2>&1 || die "sign in first with: gh auth login"

# Pin author and committer to your git identity, so nothing in the environment can put another name on
# a deploy commit.
name=$(git -C "$SRC" config user.name || true)
email=$(git -C "$SRC" config user.email || true)
[ -n "$name" ] && [ -n "$email" ] || die "set git user.name and user.email first"
if printf '%s %s' "$name" "$email" | grep -qiE 'claude|anthropic'; then die "refusing to commit as $name"; fi
export GIT_AUTHOR_NAME="$name" GIT_AUTHOR_EMAIL="$email" GIT_COMMITTER_NAME="$name" GIT_COMMITTER_EMAIL="$email"

src_sha=$(git -C "$SRC" rev-parse --short main)
if [ -n "$(git -C "$SRC" status --porcelain)" ]; then
  echo "Note: uncommitted changes in this repository are not deployed; deploying main at $src_sha." >&2
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

repo_exists() { gh repo view "$1" --json name >/dev/null 2>&1; }
repo_field() { gh repo view "$1" --json "$2" --jq ".$2"; }

# Make the current directory's files the single commit on $1's main. Creates the repo if it's missing,
# force-pushes if its main is anything other than that one commit, and leaves it alone otherwise. Sets
# published=yes when it created or replaced the repo.
publish() { # $1 = owner/name, $2 = where the files come from (for messages)
  local repo=$1 from=$2 current="" others
  published=no
  git init -q -b main
  git config core.autocrlf false
  git add -A
  git commit -q -m "$COMMIT_MESSAGE"
  [ "$(git log -1 --format='%an <%ae>|%cn <%ce>')" = "$name <$email>|$name <$email>" ] ||
    die "commit identity is not $name"
  [ -z "$(git log -1 --format='%(trailers)')" ] || die "commit has trailers"

  if ! repo_exists "$repo"; then
    gh repo create "$repo" --"$VISIBILITY" --source . --push >/dev/null
    published=yes
    echo "$repo: created from $from ($src_sha)"
  else
    if [ "$(repo_field "$repo" isEmpty)" = false ] &&
      [ "$(gh api "repos/$repo/commits?sha=main&per_page=2" --jq length 2>/dev/null || echo 0)" = 1 ]; then
      current=$(gh api "repos/$repo/commits/main" --jq '.commit.tree.sha + " " + .commit.message' 2>/dev/null || true)
    fi
    if [ "$current" = "$(git rev-parse 'HEAD^{tree}') $COMMIT_MESSAGE" ]; then
      echo "$repo: already one commit matching $from"
    else
      git remote add origin "https://github.com/$repo.git"
      git push -q --force origin main
      gh repo edit "$repo" --default-branch main >/dev/null
      published=yes
      echo "$repo: replaced with one commit from $from ($src_sha)"
    fi
  fi

  others=$(gh api "repos/$repo/branches" --jq '.[].name' | grep -vx main || true)
  if [ -n "$others" ]; then
    echo "Warning: $repo has branches besides main, each with its own commits:" $others >&2
  fi
}

# The fresh commit shares no history with the one it replaces, so the validations workflow's push path
# filters don't fire; start the harness by hand. Its concurrency group cancels a run the push did start.
# A brand-new repo can take a few seconds to register the workflow, hence the retries.
start_validations() { # $1 = owner/name
  local attempt
  for attempt in 1 2 3 4 5 6; do
    if gh workflow run validations.yml -R "$1" --ref main >/dev/null 2>&1; then
      echo "$1: started the validations workflow (gh run list -R $1 --limit 1)"
      return 0
    fi
    sleep 5
  done
  echo "Warning: couldn't start the validations workflow on $1; run: gh workflow run validations.yml -R $1" >&2
}

# Publish the class zip as $1's release, tagged RELEASE_TAG on main. A new or replaced commit gets a
# new release (the old release and its tag are deleted first); otherwise an existing release that holds
# the zip is left alone.
publish_release() { # $1 = owner/name, $2 = the zip
  local repo=$1 zip=$2 notes
  if [ "$published" = no ] &&
    gh release view "$RELEASE_TAG" -R "$repo" --json assets --jq '.assets[].name' 2>/dev/null | grep -qx "$ZIP_NAME"; then
    echo "$repo: release $RELEASE_TAG already holds $ZIP_NAME"
    return 0
  fi
  gh release delete "$RELEASE_TAG" -R "$repo" --cleanup-tag --yes >/dev/null 2>&1 || true
  notes="The course materials and lab folders for this class."
  gh release create "$RELEASE_TAG" "$zip" -R "$repo" --target main --latest --title "Student Download" --notes "$notes" >/dev/null
  echo "$repo: published $ZIP_NAME in release $RELEASE_TAG"
}

# Delete every release and tag except RELEASE_TAG, so the class repo keeps one of each.
prune_releases() { # $1 = owner/name
  local repo=$1 tag
  for tag in $(gh release list -R "$repo" --limit 100 --json tagName --jq '.[].tagName'); do
    [ "$tag" = "$RELEASE_TAG" ] && continue
    gh release delete "$tag" -R "$repo" --cleanup-tag --yes >/dev/null
    echo "$repo: deleted release $tag"
  done
  for tag in $(gh api "repos/$repo/tags?per_page=100" --jq '.[].name'); do
    [ "$tag" = "$RELEASE_TAG" ] && continue
    gh api -X DELETE "repos/$repo/git/refs/tags/$tag" >/dev/null
    echo "$repo: deleted tag $tag"
  done
}

deploy_class_repo() {
  local repo="$CLASS_ORG/$CLASS_REPO" dir="$work/class" zip="$work/$ZIP_NAME"
  mkdir -p "$dir"
  git -C "$SRC" -c core.autocrlf=false archive main | tar -x -C "$dir"
  bash "$SRC/courseware/utils/release.sh" "$zip" >/dev/null
  (
    cd "$dir"
    publish "$repo" main
    publish_release "$repo" "$zip"
    prune_releases "$repo"
    if [ "$published" = yes ] && [ -f .github/workflows/validations.yml ]; then start_validations "$repo"; fi
  )
}

deploy_class_repo

echo
repo="$CLASS_ORG/$CLASS_REPO"
commits=$(gh api "repos/$repo/commits?sha=main&per_page=100" --jq length)
releases=$(gh api "repos/$repo/releases?per_page=100" --jq length)
gh repo view "$repo" --json url,visibility \
  --jq "\"\(.url)  \(.visibility | ascii_downcase), $commits commit(s) on main, $releases release(s)\""
