"""The lab apps' requirements.txt: every package the app needs, pinned, compiled from pyproject.toml.

Students install each lab folder with pip (no uv on their machines):

    py -m venv .venv
    .venv\\Scripts\\python -m pip install -r requirements.txt

so requirements.txt is the apps' lock. It pins every package, the development tools included, as uv
resolves pyproject.toml for every Python the app declares (requires-python) with no package newer
than CUTOFF, without hashes (hex digests hold digit runs the number scan and corporate DLP flag) and
without a header. Only maintainers run this, with uv; courseware/utils/pin_requirements.py writes the
result into the base apps and every final stage, and the apps gate checks it's current.
"""

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

REQUIREMENTS = "requirements.txt"
# The lab stack's freeze: no package released after this time is locked.
CUTOFF = "2026-11-29T00:00:00Z"
LOCK = ("uv", "lock", "--exclude-newer", CUTOFF)
EXPORT = (
    "uv",
    "export",
    "--frozen",
    "--all-groups",
    "--no-emit-project",
    "--no-hashes",
    "--no-header",
    "--format",
    "requirements.txt",
)


def _run(args: tuple[str, ...], cwd: Path) -> str:
    result = subprocess.run(
        args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", check=False
    )
    if result.returncode != 0:
        raise RuntimeError(f"{' '.join(args)} failed in {cwd}:\n{result.stderr}")
    return result.stdout


def compile_requirements(app: Path) -> str:
    """requirements.txt for an app folder, from its pyproject.toml (needs uv and the package index)."""
    with tempfile.TemporaryDirectory(prefix="pin-") as scratch:
        work = Path(scratch)
        for name in ("pyproject.toml", "README.md"):
            shutil.copy2(app / name, work / name)
        _run(LOCK, work)
        return _run(EXPORT, work).replace("\r\n", "\n")


REQUIREMENT_PIN = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)==([^\s;]+)", re.MULTILINE)


def normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def pins(requirements: str) -> set[tuple[str, str]]:
    """(name, version) for each `name==version` line of a requirements file."""
    return {(normalize(name), version) for name, version in REQUIREMENT_PIN.findall(requirements)}
