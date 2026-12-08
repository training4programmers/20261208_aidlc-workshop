"""Check a student machine for the AIDLC workshop.

Run it from the setup folder of the class files with the Python the lab folders will use (it needs
only the standard library):

    py check_setup.py --track kiro
    py check_setup.py --track copilot

It checks that Python is new enough, the tools each track needs, that GitHub and the package index
pip uses are reachable, and that Activity 01's end folder for the track installs with this Python
and pip and its tests pass. The install and the tests run in a temporary copy of that folder,
deleted afterwards, so the check changes nothing in the class files.
Exit code 0 means every check passed.
"""

import argparse
import base64
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

# The folder that holds setup/ and activities/: the class folder, or courseware/ in the repo.
COURSEWARE = Path(__file__).resolve().parents[1]
# What a test run writes into a folder, left out of the copy if the student already ran the tests.
GENERATED = shutil.ignore_patterns(".venv", ".pytest_cache", ".ruff_cache", "__pycache__", "*.db")
# The oldest Python the lab folders run on (MIN_PYTHON in the course's validations/support.py, which
# checks the two agree).
MIN_PYTHON = (3, 11)
results: list[tuple[bool, str, str]] = []


def record(ok: bool, name: str, detail: str) -> None:
    # Keep the report printable on any console code page.
    printable = detail.encode("ascii", "replace").decode("ascii")
    detail = " ".join(word for word in printable.split() if word.strip("?|"))
    results.append((ok, name, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")


def run(
    args: list[str], cwd: Path | None = None, timeout: int = 300, env: dict[str, str] | None = None
) -> tuple[int, str]:
    # Resolve the program first: on Windows, tools such as kiro and code are .cmd launchers that
    # only start when given their full path.
    path = (env or os.environ).get("PATH")
    program = shutil.which(args[0], path=path) or args[0]
    try:
        completed = subprocess.run(
            [program, *args[1:]],
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
            env=env,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        return 1, str(error)
    return completed.returncode, ((completed.stdout or "") + (completed.stderr or "")).strip()


def check_command(
    name: str, args: list[str], expect: str = "", env: dict[str, str] | None = None
) -> None:
    if shutil.which(args[0], path=(env or os.environ).get("PATH")) is None:
        record(False, name, f"'{args[0]}' isn't on PATH")
        return
    code, output = run(args, timeout=60, env=env)
    lines = output.splitlines()
    matching = [line for line in lines if expect and expect in line]
    readable = [line for line in lines if any(ch.isalnum() for ch in line)]
    versions = [line for line in readable if "version" in line.lower()]
    first_line = (matching or versions or readable or [""])[0]
    ok = code == 0 and expect in output
    record(ok, name, first_line if ok else f"exit {code}: {first_line or 'no output'}")


def check_url(name: str, url: str) -> None:
    # A mirror URL can carry credentials (https://user:token@host/simple). Send them as a basic-auth
    # header instead, so they never appear in the report.
    parts = urllib.parse.urlsplit(url)
    host = parts.netloc.rpartition("@")[2]
    request = urllib.request.Request(parts._replace(netloc=host).geturl())
    if parts.username is not None:
        user = urllib.parse.unquote(parts.username)
        password = urllib.parse.unquote(parts.password or "")
        token = base64.b64encode(f"{user}:{password}".encode()).decode("ascii")
        request.add_header("Authorization", f"Basic {token}")
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            record(200 <= response.status < 400, name, f"HTTP {response.status}")
    except Exception as error:  # report any network failure, whatever its type
        record(False, name, f"{type(error).__name__}: {error}")


def install_and_test(copy: Path) -> None:
    # The lab folder's own setup: a .venv from this Python, then pip, then the tests.
    code, output = run([sys.executable, "-m", "venv", ".venv"], cwd=copy)
    record(code == 0, "python -m venv", ".venv created" if code == 0 else output[-300:])
    if code != 0:
        return
    python = copy / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    install = [str(python), "-m", "pip", "install", "--disable-pip-version-check", "--quiet"]
    code, output = run([*install, "-r", "requirements.txt"], cwd=copy)
    record(code == 0, "pip install", "packages installed" if code == 0 else output[-300:])
    if code != 0:
        return
    code, output = run([str(python), "-m", "pytest", "-q"], cwd=copy)
    last = output.splitlines()[-1] if output else ""
    record(code == 0, "pytest", last)


def check_activity(track: str) -> None:
    folder = COURSEWARE / "activities" / "01-orient-the-assistant" / track / "end"
    if not (folder / "pyproject.toml").is_file():
        record(False, "Activity 01 folder", f"{folder} has no pyproject.toml")
        return
    # Work on a copy so the check leaves no .venv or test cache in the folder the student opens.
    with tempfile.TemporaryDirectory(prefix="aidlc-check-", ignore_cleanup_errors=True) as temp:
        copy = Path(temp) / "end"
        shutil.copytree(folder, copy, ignore=GENERATED)
        install_and_test(copy)


def package_index() -> tuple[str, str]:
    """(name, URL) of the index pip installs from: a mirror when one is set, else PyPI."""
    mirror = os.environ.get("PIP_INDEX_URL", "").strip()
    if not mirror:
        code, output = run([sys.executable, "-m", "pip", "config", "get", "global.index-url"])
        mirror = output.strip() if code == 0 else ""
    return ("package mirror", mirror) if mirror else ("PyPI", "https://pypi.org/simple")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--track", choices=["kiro", "copilot"], required=True)
    options = parser.parse_args()

    # The Python running this check is the one `py -m venv .venv` uses in the lab folders.
    print(f"Python {sys.version.split()[0]} at {sys.executable}")
    minimum = ".".join(map(str, MIN_PYTHON))
    record(sys.version_info >= MIN_PYTHON, f"Python {minimum} or later", sys.version.split()[0])
    check_command("git", ["git", "--version"], "git version")
    if options.track == "kiro":
        check_command("kiro", ["kiro", "--version"])
    else:
        check_command("VS Code", ["code", "--version"])
    check_url("github.com", "https://github.com/")
    name, index = package_index()
    check_url(name, f"{index.rstrip('/')}/fastapi/")
    check_activity(options.track)

    failed = [name for ok, name, _ in results if not ok]
    print()
    print("All checks passed." if not failed else f"{len(failed)} failed: {', '.join(failed)}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
