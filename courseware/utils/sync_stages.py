"""Rebuild every activity's begin/ and end/ folders and every demo's start/ and live/ folders.

Each activity and demo folder holds kiro/ and copilot/, each with three stage folders:

    activities   begin/   end/    solution/    (the student works in end/)
    demos        start/   live/   completed/   (the instructor works in live/)

The final stage (solution/ or completed/) is authored; this script derives the other two:

    01/<track>/<first>     the base app (starter-app for activities, demo-app for demos); the
                           Copilot track also keeps the Spec Kit scaffolding (.github/skills/ and
                           .specify/) already in 01/copilot/<first>
    NN/<track>/<first>     a copy of (NN-1)/<track>/<final>, plus the pair's inputs (folders
                           authored in NN/<track>/<final>, such as Activity 04's review/)
    NN/<track>/<working>   a copy of NN/<track>/<first>

Run it after changing a base app or any final stage (after pin_requirements.py, for a dependency
change), then run the validations:

    uv run --project courseware/validations python courseware/utils/sync_stages.py

Local state (.venv, caches, *.db) is never copied, and the working folder is replaced wholesale,
which also resets it after a rehearsal.
"""

import os
import shutil
import stat
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validations"))

from support import APPS, COPY_IGNORE, KINDS, PAIR_SLUGS, TRACKS, Pair  # noqa: E402

SPEC_KIT_SCAFFOLDING = (".github/skills", ".specify")


def _make_writable_and_retry(function, path, _exc):  # noqa: ANN001
    os.chmod(path, stat.S_IWRITE)
    function(path)


def replace_tree(source: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination, onexc=_make_writable_and_retry)
    shutil.copytree(source, destination, ignore=COPY_IGNORE)


def build_first_stage(kind: str, track: str) -> None:
    first = Pair(kind, PAIR_SLUGS[0]).first(track)
    app = KINDS[kind][0]
    with tempfile.TemporaryDirectory() as scratch:
        kept = Path(scratch) / "kept"
        if track == "copilot":
            for name in SPEC_KIT_SCAFFOLDING:
                if not (first / name).is_dir():
                    sys.exit(f"{first / name} is missing: run specify init there first")
                shutil.copytree(first / name, kept / name, ignore=COPY_IGNORE)
        replace_tree(APPS / app, first)
        if kept.is_dir():
            shutil.copytree(kept, first, dirs_exist_ok=True)


def sync_track(kind: str, track: str) -> None:
    build_first_stage(kind, track)
    for previous, slug in zip((None, *PAIR_SLUGS), PAIR_SLUGS):
        pair = Pair(kind, slug)
        if previous is not None:
            replace_tree(Pair(kind, previous).final(track), pair.first(track))
            for name in pair.inputs:
                shutil.copytree(
                    pair.final(track) / name, pair.first(track) / name, ignore=COPY_IGNORE
                )
        replace_tree(pair.first(track), pair.working(track))
        first, working, _ = pair.stages
        print(f"{kind}/{slug}/{track}: {first} and {working} rebuilt")


def main() -> None:
    for kind in KINDS:
        for track in TRACKS:
            sync_track(kind, track)


if __name__ == "__main__":
    main()
