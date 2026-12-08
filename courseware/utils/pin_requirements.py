"""Write each lab app's requirements.txt, the lock students install with pip.

For each base app (starter-app for the activities, demo-app for the demos) this compiles
requirements.txt from its pyproject.toml (validations/pinning.py: uv, no package newer than the lab
stack's cutoff) and writes it into the base app and into every final stage built from it
(solution/ or completed/, both tracks), which share the app's dependencies. Run it after changing a
dependency pin in pyproject.toml, then rebuild the other stages and run the validations:

    uv run --project courseware/validations python courseware/utils/pin_requirements.py
    uv run --project courseware/validations python courseware/utils/sync_stages.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validations"))

import pinning  # noqa: E402
from support import APPS, KINDS, TRACKS, pairs  # noqa: E402


def main() -> None:
    for kind, (app, _) in KINDS.items():
        requirements = pinning.compile_requirements(APPS / app).encode("utf-8")
        targets = [APPS / app] + [pair.final(track) for pair in pairs(kind) for track in TRACKS]
        for folder in targets:
            (folder / pinning.REQUIREMENTS).write_bytes(requirements)
        print(f"{app}: {pinning.REQUIREMENTS} written to {len(targets)} folders")


if __name__ == "__main__":
    main()
