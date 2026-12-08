"""Gate: both base apps are healthy, clean of AI customization files, and free of real-looking numbers."""

import re
import shutil
import tomllib
from collections.abc import Callable
from pathlib import Path

import pytest

import pinning
from support import (
    APPS,
    COURSEWARE,
    MIN_PYTHON,
    REPO,
    copy_app,
    files_under,
    repo_files,
    run,
    source_files,
)

APP_NAMES = ("starter-app", "demo-app")
SPEC_KIT_INIT = COURSEWARE / "activities" / "01-orient-the-assistant" / "copilot" / "begin"
SEED_TESTS = {"starter-app": "42 passed", "demo-app": "24 passed"}

# Customization files the base apps must not contain: pair 01 adds them.
FORBIDDEN = (
    ".github/copilot-instructions.md",
    "AGENTS.md",
    "CLAUDE.md",
    ".kiro/",
    ".specify/",
    ".github/skills/",
    ".github/agents/",
    ".github/prompts/",
    ".github/instructions/",
    ".mcp.json",
    ".vscode/mcp.json",
)


def lint_commands(python: Path) -> list[list[str]]:
    # The same commands as the apps' CI, with the Python of a venv that pip installed.
    return [
        [str(python), "-m", "ruff", "check"],
        [str(python), "-m", "ruff", "format", "--check"],
    ]


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_lint_format_dependencies_and_tests(
    app: str, tmp_path: Path, venv_python: Callable[[Path, tuple[int, int]], Path]
) -> None:
    work = copy_app(app, tmp_path / app)
    python = venv_python(work / pinning.REQUIREMENTS, MIN_PYTHON)
    for command in [*lint_commands(python), [str(python), "scripts/check_dependencies.py"]]:
        result = run(command, work)
        assert result.returncode == 0, f"{' '.join(command)} in {app}:\n{result.stdout}{result.stderr}"
    result = run([str(python), "-m", "pytest", "-q", "-p", "no:cacheprovider"], work)
    assert result.returncode == 0, result.stdout + result.stderr
    assert SEED_TESTS[app] in result.stdout, result.stdout


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_lint_passes_after_spec_kit_init(
    app: str, tmp_path: Path, venv_python: Callable[[Path, tuple[int, int]], Path]
) -> None:
    # A Copilot-track repo holds Spec Kit's Python scripts in .specify/; CI's Ruff steps must pass
    # there too. Activity 01's Copilot begin folder holds what `specify init` writes.
    work = copy_app(app, tmp_path / app)
    shutil.copytree(SPEC_KIT_INIT / ".specify", work / ".specify")
    assert any((work / ".specify").rglob("*.py")), "no Spec Kit scripts to lint"
    for command in lint_commands(venv_python(work / pinning.REQUIREMENTS, MIN_PYTHON)):
        result = run(command, work)
        assert result.returncode == 0, f"{' '.join(command)} in {app}:\n{result.stdout}{result.stderr}"


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_requirements_are_current(app: str) -> None:
    # requirements.txt is the apps' lock: what pinning.py compiles from pyproject.toml today.
    # Comparing the pins, not the text, keeps the gate independent of the uv release's formatting.
    committed = (APPS / app / pinning.REQUIREMENTS).read_text(encoding="utf-8")
    assert pinning.pins(committed) == pinning.pins(pinning.compile_requirements(APPS / app))


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_is_a_pip_project_for_the_oldest_python(app: str) -> None:
    # Students have pip and whatever Python they have, so nothing in an app may need uv, and the app
    # declares the oldest Python the validations run it on.
    names = source_files(APPS / app)
    assert not {"uv.lock", ".python-version"} & set(names)
    pyproject = tomllib.loads((APPS / app / "pyproject.toml").read_text(encoding="utf-8"))
    assert "build-system" not in pyproject
    assert "uv" not in pyproject.get("tool", {})
    minimum = ".".join(map(str, MIN_PYTHON))
    assert pyproject["project"]["requires-python"] == f">={minimum}"
    assert pyproject["tool"]["ruff"]["target-version"] == "py" + minimum.replace(".", "")
    assert pyproject["tool"]["pytest"]["ini_options"]["pythonpath"] == ["src"]


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_has_no_ai_customization_files(app: str) -> None:
    present = [
        path
        for path in files_under(APPS / app)
        if any(path == item or path.startswith(item) for item in FORBIDDEN)
    ]
    assert present == []


def luhn_valid(digits: str) -> bool:
    total = 0
    for index, char in enumerate(reversed(digits)):
        value = int(char)
        if index % 2 == 1:
            value = value * 2 - 9 if value > 4 else value * 2
        total += value
    return total % 10 == 0


def iban_valid(candidate: str) -> bool:
    rearranged = candidate[4:] + candidate[:4]
    numeric = "".join(str(int(ch, 36)) for ch in rearranged)
    return int(numeric) % 97 == 1


TEXT_SUFFIXES = {".md", ".py", ".toml", ".yml", ".yaml", ".json", ".csv", ".txt", ".kiro", ".mjs"}
CARD_LIKE = re.compile(r"(?<![\d.])\d{13,19}(?![\d.])")
IBAN_LIKE = re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b")


def is_spec_kit_hash_manifest(path: Path) -> bool:
    # specify init records a SHA-256 hex digest of every file it writes; digit runs inside a digest
    # aren't numbers, and the file is Spec Kit's own.
    return path.parent.name == "integrations" and path.parent.parent.name == ".specify" and path.name.endswith(
        ".manifest.json"
    )


def text_files() -> list[Path]:
    return [
        p
        for p in repo_files(REPO)
        if (p.suffix in TEXT_SUFFIXES or p.name == ".config.kiro")
        and p.name != "uv.lock"
        and not is_spec_kit_hash_manifest(p)
    ]


def test_no_number_is_a_valid_card_number_or_iban() -> None:
    offenders = []
    for path in text_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        offenders += [f"{path.relative_to(REPO)}: {m}" for m in CARD_LIKE.findall(text) if luhn_valid(m)]
        offenders += [f"{path.relative_to(REPO)}: {m}" for m in IBAN_LIKE.findall(text) if iban_valid(m)]
    assert offenders == []


def test_text_files_were_found() -> None:
    assert len(text_files()) > 100
    assert (COURSEWARE / "apps").is_dir()
