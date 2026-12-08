"""Gate: the courseware has the shape the course profile describes, and its indexes agree."""

import re
import subprocess
from pathlib import Path

import pytest

from support import (
    APPS,
    BONUS_ACTIVITY,
    COURSEWARE,
    KINDS,
    PAIR_SLUGS,
    REPO,
    STAGES,
    TRACKS,
    Pair,
    fenced_blocks,
    fenced_blocks_with_language,
    files_under,
    in_release,
    pairs,
    release_exclusions,
    repo_files,
    source_files,
)

PAIR_FOLDER = re.compile(r"^\d\d-[a-z0-9-]+$")


@pytest.mark.parametrize("kind", ["activities", "demos"])
def test_pair_folders_are_exactly_the_four_slugs(kind: str) -> None:
    folders = sorted(p.name for p in (COURSEWARE / kind).iterdir() if p.is_dir())
    bonus = [BONUS_ACTIVITY] if kind == "activities" else []
    assert folders == [*PAIR_SLUGS, *bonus]
    assert all(PAIR_FOLDER.match(name) for name in folders)


# An activity has a shared README and one per track; a demo has one README covering both tools.
READMES = {
    "activities": {"README.md", "README-kiro.md", "README-copilot.md"},
    "demos": {"README.md"},
}


@pytest.mark.parametrize("pair", pairs(), ids=lambda p: f"{p.kind}/{p.slug}")
def test_pair_has_its_readmes_and_three_stage_folders_per_track(pair: Pair) -> None:
    for name in READMES[pair.kind]:
        assert (pair.path / name).is_file(), f"missing {name}"
    assert {p.name for p in pair.path.iterdir()} <= {*READMES[pair.kind], "assets", *TRACKS}
    for track in TRACKS:
        assert sorted(p.name for p in (pair.path / track).iterdir()) == sorted(pair.stages)
        for stage in pair.stages:
            assert source_files(pair.stage(track, stage)), f"{track}/{stage} is empty"


def pair_markdown(pair: Pair) -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in sorted(pair.path.glob("README*.md")))


@pytest.mark.parametrize("pair", pairs(), ids=lambda p: f"{p.kind}/{p.slug}")
def test_every_asset_appears_verbatim_in_a_readme(pair: Pair) -> None:
    assets = pair.path / "assets"
    if not assets.is_dir():
        pytest.skip("no assets")
    blocks = [block.strip() for block in fenced_blocks(pair_markdown(pair))]
    for name, path in files_under(assets).items():
        content = path.read_text(encoding="utf-8").strip()
        assert content in blocks, f"assets/{name} isn't shown verbatim as a fenced block"


STAGE_NAMES = "|".join(sorted({stage for stages in STAGES.values() for stage in stages}))
STAGE_PATH = re.compile(rf"\b(?:kiro|copilot)/(?:{STAGE_NAMES})\b/?[^\s`)\]\"'<>]*")


@pytest.mark.parametrize("pair", pairs(), ids=lambda p: f"{p.kind}/{p.slug}")
def test_every_stage_path_a_readme_names_exists(pair: Pair) -> None:
    missing = [
        ref
        for ref in set(STAGE_PATH.findall(pair_markdown(pair)))
        if not (pair.path / ref.rstrip(".,;:")).exists()
    ]
    assert missing == []


# The only terminal commands a demo or an activity runs, one per code block: the folder's two setup
# commands (a .venv, then pip), and the tests and the app with that .venv's Python.
VENV_PYTHON = r"\.venv\\Scripts\\python"
LAB_COMMAND = re.compile(
    r"^(?:py -m venv \.venv"
    rf"|{VENV_PYTHON} -m pip install -r requirements\.txt"
    rf"|{VENV_PYTHON} -m (?:pytest|fastapi dev)\b[^\n;|&]*)$"
)
SHELL_LANGUAGES = {"powershell", "pwsh", "ps1", "bash", "sh", "shell", "console", "cmd", "bat"}


@pytest.mark.parametrize("pair", pairs(), ids=lambda p: f"{p.kind}/{p.slug}")
def test_terminal_blocks_hold_one_test_or_run_command(pair: Pair) -> None:
    blocks = [
        body.strip()
        for language, body in fenced_blocks_with_language(pair_markdown(pair))
        if language in SHELL_LANGUAGES or language == ""
    ]
    offenders = [block for block in blocks if not LAB_COMMAND.match(block)]
    assert offenders == []


# In an app's README, each command has its own terminal block, for copy and paste: one line that
# doesn't start with whitespace (a command's continuation lines are indented).
APP_READMES = [APPS / app / "README.md" for app, _ in KINDS.values()] + [
    pair.stage(track, stage) / "README.md"
    for pair in pairs()
    for track in TRACKS
    for stage in pair.stages
]


@pytest.mark.parametrize("readme", APP_READMES, ids=lambda p: p.relative_to(COURSEWARE).as_posix())
def test_app_readme_terminal_blocks_hold_one_command_each(readme: Path) -> None:
    blocks = [
        body
        for language, body in fenced_blocks_with_language(readme.read_text(encoding="utf-8"))
        if language in SHELL_LANGUAGES
    ]
    assert blocks
    commands = [sum(1 for line in b.splitlines() if line and not line[0].isspace()) for b in blocks]
    assert [block for block, count in zip(blocks, commands, strict=True) if count != 1] == []


# The bonus activity is one README, for both tools, with no stage folders. Its terminal blocks run
# git, to open a real pull request, or the tests.
BONUS_COMMAND = re.compile(rf"^(?:git |{VENV_PYTHON} -m pytest\b)[^\n;|&]*$")


def test_bonus_activity_is_one_readme() -> None:
    bonus = COURSEWARE / "activities" / BONUS_ACTIVITY
    assert sorted(p.name for p in bonus.iterdir()) == ["README.md"]


def test_bonus_terminal_blocks_run_only_git_or_the_tests() -> None:
    markdown = (COURSEWARE / "activities" / BONUS_ACTIVITY / "README.md").read_text(encoding="utf-8")
    lines = [
        line.strip()
        for language, body in fenced_blocks_with_language(markdown)
        if language in SHELL_LANGUAGES or language == ""
        for line in body.strip().splitlines()
    ]
    assert lines
    assert [line for line in lines if not BONUS_COMMAND.match(line)] == []


# The class zip students extract (courseware/utils/release.sh) leaves out the maintainers' files, among
# them the root agent guides an assistant could read from a stage folder, the instructor guides, the
# base apps, the decks' PowerPoint copies, and the setup guide and Coordinator Checklist, and keeps
# everything else.
RELEASE_LEAVES_OUT = (
    ".claude",
    "AGENTS.md",
    "CLAUDE.md",
    "courseware/validations",
    "courseware/instructor",
    "courseware/apps",
    "courseware/slides/pptx",
    "courseware/setup/SETUP-STUDENT-MACHINES.md",
    "courseware/setup/COORDINATOR-CHECKLIST.md",
)
RELEASE_KEEPS = (
    "README.md",
    "LICENSE",
    "courseware/activities",
    "courseware/demos",
    "courseware/docs",
    "courseware/setup/check_setup.py",
    "courseware/slides/pdf",
    "courseware/outline/pdf",
    "courseware/diagrams/png",
)


def test_class_zip_leaves_out_only_the_maintainers_files() -> None:
    exclusions = release_exclusions()
    tracked = [p.relative_to(REPO).as_posix() for p in repo_files()]
    for entry in exclusions:
        assert any(n == entry or n.startswith(entry + "/") for n in tracked), f"{entry} matches no file"
        clashes = [k for k in RELEASE_KEEPS if k == entry or k.startswith(entry + "/") or entry.startswith(k + "/")]
        assert clashes == [], f"{entry} would leave course content out of the zip"
    assert [name for name in RELEASE_LEAVES_OUT if in_release(REPO / name)] == []
    # release.sh hands git the same list as exclude pathspecs, which match from the root only; git must
    # pick the files in_release picks.
    def git_files(*pathspecs: str) -> set[str]:
        listed = subprocess.run(["git", "ls-files", "-z", "--", ".", *pathspecs], cwd=REPO, capture_output=True)
        if listed.returncode != 0:
            pytest.skip("not a git checkout")
        return {n for n in listed.stdout.decode("utf-8").split("\0") if n}

    kept = git_files(*[f":(exclude,literal){entry}" for entry in exclusions])
    assert kept == {n for n in git_files() if in_release(REPO / n)}


# In an activity, students write their own prompts, with a sample in a collapsed "Possible prompt"
# block. Outside one, a text block is a fixed input of one line: a bare command or a short answer.
DETAILS = re.compile(r"<details>\s*<summary>(?P<summary>.*?)</summary>.*?</details>", re.DOTALL)


@pytest.mark.parametrize("track", TRACKS)
@pytest.mark.parametrize("pair", pairs("activities"), ids=lambda p: p.slug)
def test_activity_prompts_are_samples_in_a_possible_prompt_block(pair: Pair, track: str) -> None:
    markdown = (pair.path / f"README-{track}.md").read_text(encoding="utf-8")
    outside = DETAILS.sub(
        lambda m: "" if m.group("summary").strip() == "Possible prompt" else m.group(0), markdown
    )
    offenders = [
        body
        for language, body in fenced_blocks_with_language(outside)
        if language == "text" and len(body.strip().splitlines()) > 1
    ]
    assert offenders == []


def test_decks_are_welcome_plus_one_per_module() -> None:
    decks = sorted(p.name for p in (COURSEWARE / "slides" / "md").glob("*.md"))
    assert len(decks) == 5
    assert decks[0] == "00-Welcome-Slides.md"
    assert [d[:2] for d in decks] == ["00", "01", "02", "03", "04"]


def test_docs_index_lists_every_chapter() -> None:
    index = (COURSEWARE / "docs" / "README.md").read_text(encoding="utf-8")
    modules = sorted(p for p in (COURSEWARE / "docs").iterdir() if p.is_dir())
    assert [m.name[:9] for m in modules] == [f"module-0{n}" for n in range(1, 5)]
    for module in modules:
        for chapter in sorted(module.glob("*.md")):
            assert f"{module.name}/{chapter.name}" in index, f"{chapter.name} isn't in docs/README.md"


def table_rows(markdown: str, first_cell: str) -> list[str]:
    """Rows of the first Markdown table whose rows start with a cell matching first_cell."""
    pattern = re.compile(rf"^\|\s*{first_cell}\s*\|", re.MULTILINE)
    return pattern.findall(markdown)


@pytest.mark.parametrize(
    ("index", "first_cell", "count"),
    [
        ("activities/README.md", r"0[1-5]", 5),
        ("demos/README.md", r"0[1-4]", 4),
        ("slides/README.md", r"0[0-4]", 5),
        ("diagrams/README.md", r"\[`?0[1-4]-[a-z0-9-]+`?\]\([^)]*\)", None),
    ],
)
def test_index_tables_have_one_row_per_item(index: str, first_cell: str, count: int | None) -> None:
    rows = table_rows((COURSEWARE / index).read_text(encoding="utf-8"), first_cell)
    if count is None:
        count = len(list((COURSEWARE / "diagrams" / "svg").glob("*.svg")))
    assert len(rows) == count
