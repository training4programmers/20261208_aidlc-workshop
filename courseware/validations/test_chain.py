"""Gate: each activity's begin, end, and solution folders and each demo's start, live, and completed
folders form one chain from their base app; every final stage installs with pip alone and passes the
apps' CI commands on the oldest Python the apps declare, and its tests on the newest; the tracks agree
on the code; the change-request tests fail on the untouched base apps; task requirement references
resolve."""

import filecmp
import importlib.util
import json
import re
from collections.abc import Callable
from pathlib import Path

import pytest

import pinning
from support import (
    APPS,
    COURSEWARE,
    KINDS,
    MIN_PYTHON,
    NEWEST_PYTHON,
    PAIR_SLUGS,
    TRACK_SPECIFIC,
    TRACKS,
    Pair,
    copy_app,
    overlay,
    pairs,
    run,
    source_files,
)

VenvPython = Callable[[Path, tuple[int, int]], Path]


def pytest_command(python: Path) -> list[str]:
    return [str(python), "-m", "pytest", "-q", "-p", "no:cacheprovider"]


def ci_commands(python: Path) -> list[list[str]]:
    # The same commands as the apps' CI, with the Python of a venv that pip installed. Each app's Ruff
    # settings exclude .specify/, so the Copilot folders (which hold Spec Kit's own Python scripts)
    # pass them as a real repo must.
    return [
        [str(python), "-m", "ruff", "check"],
        [str(python), "-m", "ruff", "format", "--check"],
        [str(python), "scripts/check_dependencies.py"],
        pytest_command(python),
    ]


SPEC_KIT_SCAFFOLDING = (".github/skills/", ".specify/")
# Where each kind's Spec Kit feature pointer leads, from its pair 02's final stage onward.
FEATURE_DIRECTORY = {
    "activities": "specs/001-daily-transfer-limit",
    "demos": "specs/001-card-freeze",
}


def assert_checks_pass(work: Path, python: Path) -> None:
    for command in ci_commands(python):
        result = run(command, work)
        assert result.returncode == 0, f"{' '.join(command)}:\n{result.stdout}{result.stderr}"


def assert_same_files(actual: dict[str, Path], expected: dict[str, Path]) -> None:
    assert sorted(actual) == sorted(expected)
    differing = [name for name in actual if not filecmp.cmp(actual[name], expected[name], shallow=False)]
    assert differing == []


def without_track_specific(files: dict[str, Path]) -> dict[str, Path]:
    return {name: path for name, path in files.items() if not name.startswith(TRACK_SPECIFIC)}


# The stage chain: the working copy matches the first stage, and each pair starts where the previous
# one ended.

PAIRS = pairs()
FIRST_PAIRS = [pair for pair in PAIRS if pair.slug == PAIR_SLUGS[0]]
LATER = [
    (Pair(p.kind, PAIR_SLUGS[PAIR_SLUGS.index(p.slug) - 1]), p)
    for p in PAIRS
    if p.slug != PAIR_SLUGS[0]
]


def pair_id(pair: Pair) -> str:
    return f"{pair.kind}/{pair.slug}"


@pytest.mark.parametrize("track", TRACKS)
@pytest.mark.parametrize("pair", PAIRS, ids=pair_id)
def test_working_folder_is_a_copy_of_the_first_stage(pair: Pair, track: str) -> None:
    assert_same_files(source_files(pair.working(track)), source_files(pair.first(track)))


@pytest.mark.parametrize("track", TRACKS)
@pytest.mark.parametrize("pair", FIRST_PAIRS, ids=pair_id)
def test_first_pair_starts_from_its_base_app(pair: Pair, track: str) -> None:
    first = source_files(pair.first(track))
    if track == "copilot":
        scaffolding = {name for name in first if name.startswith(SPEC_KIT_SCAFFOLDING)}
        assert ".specify/memory/constitution.md" in scaffolding
        assert any(name.startswith(".github/skills/speckit-") for name in scaffolding)
        first = {name: path for name, path in first.items() if name not in scaffolding}
    app, _ = KINDS[pair.kind]
    assert_same_files(first, source_files(APPS / app))


@pytest.mark.parametrize("track", TRACKS)
@pytest.mark.parametrize(("previous", "pair"), LATER, ids=[pair_id(p) for _, p in LATER])
def test_pair_starts_where_the_previous_pair_ended(previous: Pair, pair: Pair, track: str) -> None:
    # The first stage is the previous final stage plus this pair's inputs, as its final stage has them.
    def is_input(name: str) -> bool:
        return name.split("/")[0] in pair.inputs

    first = source_files(pair.first(track))
    final = source_files(pair.final(track))
    carried = {name: path for name, path in first.items() if not is_input(name)}
    assert_same_files(carried, source_files(previous.final(track)))
    assert_same_files(
        {name: path for name, path in first.items() if is_input(name)},
        {name: path for name, path in final.items() if is_input(name)},
    )


@pytest.mark.parametrize("track", TRACKS)
@pytest.mark.parametrize("pair", PAIRS, ids=pair_id)
def test_final_stage_passes_lint_and_tests(
    pair: Pair, track: str, tmp_path: Path, venv_python: VenvPython
) -> None:
    work = tmp_path / "final"
    overlay(pair.final(track), work)
    assert_checks_pass(work, venv_python(work / pinning.REQUIREMENTS, MIN_PYTHON))


@pytest.mark.parametrize("track", TRACKS)
@pytest.mark.parametrize("pair", PAIRS, ids=pair_id)
def test_final_stage_passes_its_tests_on_the_newest_python(
    pair: Pair, track: str, tmp_path: Path, venv_python: VenvPython
) -> None:
    work = tmp_path / "final"
    overlay(pair.final(track), work)
    result = run(pytest_command(venv_python(work / pinning.REQUIREMENTS, NEWEST_PYTHON)), work)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("track", TRACKS)
@pytest.mark.parametrize("pair", PAIRS, ids=pair_id)
def test_final_stage_requirements_are_its_base_apps(pair: Pair, track: str) -> None:
    # No pair changes a dependency, so every stage installs what its base app pins
    # (courseware/utils/pin_requirements.py writes them all).
    app, _ = KINDS[pair.kind]
    actual = (pair.final(track) / pinning.REQUIREMENTS).read_bytes()
    assert actual == (APPS / app / pinning.REQUIREMENTS).read_bytes()


@pytest.mark.parametrize("pair", PAIRS, ids=pair_id)
def test_final_stage_app_files_are_identical_across_tracks(pair: Pair) -> None:
    assert_same_files(
        without_track_specific(source_files(pair.final("kiro"))),
        without_track_specific(source_files(pair.final("copilot"))),
    )


@pytest.mark.parametrize("pair", [p for p in PAIRS if p.slug != PAIR_SLUGS[0]], ids=pair_id)
def test_spec_kit_feature_pointer_is_kept_in_the_copilot_folders(pair: Pair) -> None:
    # The zip carries only committed files, so feature.json must be tracked from pair 02's end onward.
    stages = pair.stages[2:] if pair.slug == PAIR_SLUGS[1] else pair.stages
    for stage in stages:
        root = pair.stage("copilot", stage)
        pointer = json.loads((root / ".specify" / "feature.json").read_text(encoding="utf-8"))
        assert pointer == {"feature_directory": FEATURE_DIRECTORY[pair.kind]}
        assert "feature.json" not in (root / ".specify" / ".gitignore").read_text(encoding="utf-8")


def test_setup_check_names_the_same_oldest_python() -> None:
    path = COURSEWARE / "setup" / "check_setup.py"
    spec = importlib.util.spec_from_file_location("check_setup", path)
    assert spec is not None and spec.loader is not None
    check_setup = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check_setup)
    assert check_setup.MIN_PYTHON == MIN_PYTHON


# The change-request tests and the task traceability.


def change_request_test(kind: str) -> Path:
    _, test_file = KINDS[kind]
    return Pair(kind, "03-tasks-and-implementation").final("kiro") / test_file


@pytest.mark.parametrize("kind", list(KINDS))
def test_change_request_tests_fail_on_the_base_app(
    kind: str, tmp_path: Path, venv_python: VenvPython
) -> None:
    app, test_file = KINDS[kind]
    work = copy_app(app, tmp_path / app)
    (work / test_file).write_bytes(change_request_test(kind).read_bytes())

    python = venv_python(work / pinning.REQUIREMENTS, MIN_PYTHON)
    result = run([*pytest_command(python), test_file], work)

    # Exit code 1 means tests ran and failed; 2 to 5 would mean a collection or usage error.
    assert result.returncode == 1, result.stdout + result.stderr
    assert " failed" in result.stdout


REQUIREMENT_HEADING = re.compile(r"^### Requirement (\d+):", re.MULTILINE)
CRITERION = re.compile(r"^(\d+)\. ", re.MULTILINE)


def kiro_requirement_ids(requirements: str) -> set[str]:
    ids: set[str] = set()
    sections = REQUIREMENT_HEADING.split(requirements)
    for number, body in zip(sections[1::2], sections[2::2], strict=True):
        ids |= {f"{number}.{c}" for c in CRITERION.findall(body)}
    return ids


def find(kind: str, track: str, name: str) -> Path:
    final = Pair(kind, PAIR_SLUGS[-1]).final(track)
    matches = [path for rel, path in source_files(final).items() if rel.rsplit("/", 1)[-1] == name]
    assert len(matches) == 1, f"expected one {name} in {kind}/{track}, found {matches}"
    return matches[0]


@pytest.mark.parametrize("kind", list(KINDS))
def test_kiro_tasks_cite_existing_requirements(kind: str) -> None:
    known = kiro_requirement_ids(find(kind, "kiro", "requirements.md").read_text(encoding="utf-8"))
    tasks = find(kind, "kiro", "tasks.md").read_text(encoding="utf-8")
    cited = {i for line in re.findall(r"_Requirements: ([^_]+)_", tasks) for i in re.findall(r"\d+\.\d+", line)}
    assert cited, "no _Requirements:_ lines"
    assert cited <= known, f"unknown requirement ids: {sorted(cited - known)}"


@pytest.mark.parametrize("kind", list(KINDS))
def test_spec_kit_tasks_cite_existing_requirements(kind: str) -> None:
    spec = find(kind, "copilot", "spec.md").read_text(encoding="utf-8")
    known = set(re.findall(r"\*\*(FR-\d{3})\*\*", spec))
    tasks = find(kind, "copilot", "tasks.md").read_text(encoding="utf-8")
    cited = set(re.findall(r"FR-\d{3}", tasks))
    ranges = re.findall(r"FR-(\d{3}) to FR-(\d{3})", tasks)
    for start, end in ranges:
        cited |= {f"FR-{n:03d}" for n in range(int(start), int(end) + 1)}
    assert cited, "no FR references"
    assert cited <= known, f"unknown FRs: {sorted(cited - known)}"
