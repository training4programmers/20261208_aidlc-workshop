"""Shared helpers: repository paths, temporary app copies, and Markdown parsing."""

import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

VALIDATIONS = Path(__file__).resolve().parent
COURSEWARE = VALIDATIONS.parent
REPO = COURSEWARE.parent
APPS = COURSEWARE / "apps"

TRACKS = ("kiro", "copilot")
# Students make each folder's .venv with whatever Python they have (pip, no uv). The apps declare the
# oldest (requires-python; the code needs datetime.UTC and tomllib, Spec Kit's scripts 3.11), and the
# validations run every final stage's tests on it and on the newest CPython release.
# check_setup.py keeps its own copy of MIN_PYTHON; the chain gate checks the two agree.
MIN_PYTHON = (3, 11)
NEWEST_PYTHON = (3, 15)
PAIR_SLUGS = (
    "01-orient-the-assistant",
    "02-requirements-and-design",
    "03-tasks-and-implementation",
    "04-own-the-pull-request",
)
# Each pair holds <track>/<stage> folders: where it begins, a copy of that to work in, and where it
# ends. Activities name them begin/, end/ (the student's), and solution/; demos start/, live/ (the
# instructor's), and completed/.
STAGES = {
    "activities": ("begin", "end", "solution"),
    "demos": ("start", "live", "completed"),
}
# Which app each set of pairs runs on, and the change-request test file its pair 03 adds.
KINDS = {
    "activities": ("starter-app", "tests/test_daily_limit.py"),
    "demos": ("demo-app", "tests/test_card_freeze.py"),
}
# Inputs a pair adds to its first stage on top of the previous pair's final stage: authored in the
# pair's final stage and copied from there. Activity 04's review/ holds a teammate's sample pull request.
PAIR_INPUTS = {("activities", "04-own-the-pull-request"): ("review",)}
# The bonus activity: a README only, no stage folders, and no demo to pair with.
BONUS_ACTIVITY = "05-open-a-real-pull-request"
# Files that differ by tool; everything else in a final stage must be identical across the tracks.
TRACK_SPECIFIC = (
    "notes/",
    ".kiro/",
    ".specify/",
    ".github/",
    "specs/",
    "review/PR-description.md",
)
COPY_IGNORE = shutil.ignore_patterns(
    ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "*.db", "*.egg-info"
)
# Local state a run leaves behind; never part of an app's source.
LOCAL_STATE_DIRS = {".venv", "__pycache__", ".pytest_cache", ".ruff_cache"}
LOCAL_STATE_SUFFIXES = (".db", ".pyc")


@dataclass(frozen=True)
class Pair:
    kind: str
    slug: str

    @property
    def path(self) -> Path:
        return COURSEWARE / self.kind / self.slug

    @property
    def stages(self) -> tuple[str, str, str]:
        """(first, working copy, final): begin/end/solution or start/live/completed."""
        return STAGES[self.kind]

    @property
    def inputs(self) -> tuple[str, ...]:
        """Folders this pair adds to its first stage (see PAIR_INPUTS)."""
        return PAIR_INPUTS.get((self.kind, self.slug), ())

    def stage(self, track: str, stage: str) -> Path:
        return self.path / track / stage

    def first(self, track: str) -> Path:
        return self.stage(track, self.stages[0])

    def working(self, track: str) -> Path:
        return self.stage(track, self.stages[1])

    def final(self, track: str) -> Path:
        return self.stage(track, self.stages[2])


def pairs(kind: str | None = None) -> list[Pair]:
    kinds = [kind] if kind else list(KINDS)
    return [Pair(k, slug) for k in kinds for slug in PAIR_SLUGS]


def copy_app(app: str, destination: Path) -> Path:
    shutil.copytree(APPS / app, destination, ignore=COPY_IGNORE)
    return destination


def overlay(source: Path, destination: Path) -> None:
    shutil.copytree(source, destination, dirs_exist_ok=True, ignore=COPY_IGNORE)


def run(args: list[str], cwd: Path, timeout: int = 900) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )


def files_under(root: Path) -> dict[str, Path]:
    """Every file under root, keyed by its POSIX path relative to root."""
    return {p.relative_to(root).as_posix(): p for p in sorted(root.rglob("*")) if p.is_file()}


def source_files(root: Path) -> dict[str, Path]:
    """Like files_under, without the local state a run leaves behind (.venv, caches, databases)."""
    return {
        name: path
        for name, path in files_under(root).items()
        if not LOCAL_STATE_DIRS.intersection(Path(name).parts)
        and not name.endswith(LOCAL_STATE_SUFFIXES)
        and ".egg-info/" not in name
    }


def in_stage(path: Path) -> bool:
    """Whether path lies inside a pair's stage folder (a copy of a lab app), such as kiro/end/."""
    if not path.is_relative_to(COURSEWARE):
        return False
    parts = path.relative_to(COURSEWARE).parts
    return (
        len(parts) > 3
        and parts[0] in STAGES
        and parts[2] in TRACKS
        and parts[3] in STAGES[parts[0]]
    )


def is_spec_kit_generated(path: Path) -> bool:
    """Files specify init writes (skills, templates, scripts); the authored constitution isn't one."""
    posix = path.as_posix()
    if posix.endswith("/.specify/memory/constitution.md"):
        return False
    return "/.github/skills/" in posix or "/.specify/" in posix


FENCE = re.compile(
    r"^(?P<indent>[ \t]*)(?P<fence>`{3,}|~{3,})(?P<info>[^\n]*)\n(?P<body>.*?)^(?P=indent)(?P=fence)[ \t]*$",
    re.MULTILINE | re.DOTALL,
)


def fenced_blocks_with_language(markdown: str) -> list[tuple[str, str]]:
    """(language, body) for each fenced code block, with the fence's own indentation removed."""
    blocks = []
    for match in FENCE.finditer(markdown):
        indent = len(match.group("indent"))
        lines = match.group("body").splitlines()
        body = "\n".join(line[indent:] if line[:indent].strip() == "" else line for line in lines)
        language = match.group("info").strip().split(" ")[0].lower()
        blocks.append((language, body))
    return blocks


def fenced_blocks(markdown: str) -> list[str]:
    """The bodies of fenced code blocks, with the fence's own indentation removed from each line."""
    return [body for _, body in fenced_blocks_with_language(markdown)]


def strip_code(markdown: str) -> str:
    """Markdown with fenced blocks and inline code removed, for link and prose checks."""
    without_fences = FENCE.sub("", markdown)
    return re.sub(r"`[^`\n]*`", "", without_fences)


def repo_files(root: Path = REPO) -> list[Path]:
    """Every file git would track: tracked or new, never git-ignored local output (a maintainer's
    tool profiles or run logs). Without git (a zip of the repo), every file outside the caches."""
    listed = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root,
        capture_output=True,
        check=False,
    )
    if listed.returncode == 0:
        names = {n for n in listed.stdout.decode("utf-8").split("\0") if n}
        return sorted(root / n for n in names if (root / n).is_file())
    skip = {".git", ".venv", "node_modules", "__pycache__", ".pytest_cache", ".ruff_cache"}
    return sorted(
        p
        for p in root.rglob("*")
        if p.is_file() and not any(part in skip for part in p.relative_to(root).parts)
    )


def markdown_files(root: Path = REPO) -> list[Path]:
    return [p for p in repo_files(root) if p.suffix == ".md"]


RELEASE_EXCLUDE = COURSEWARE / "utils" / "release-exclude.txt"


def release_exclusions() -> list[str]:
    """The paths the class zip leaves out (courseware/utils/release.sh), from the repository root."""
    lines = RELEASE_EXCLUDE.read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def in_release(path: Path) -> bool:
    """Whether the class zip holds path (a file or folder inside the repository)."""
    name = path.relative_to(REPO).as_posix()
    return not any(name == entry or name.startswith(entry + "/") for entry in release_exclusions())
