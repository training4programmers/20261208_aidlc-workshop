"""Gates: relative links and images resolve (in the class zip too, whose course pages are HTML), every
diagram exists in all three formats, the prose follows the house style (no em dashes anywhere, no
emoji in decks), and nothing a student or an instructor uses needs uv."""

import html
import json
import posixpath
import re
import zipfile
from pathlib import Path
from urllib.parse import unquote

import pytest

from support import (
    COURSEWARE,
    REPO,
    in_release,
    in_stage,
    is_spec_kit_generated,
    markdown_files,
    repo_files,
    run,
    strip_code,
)

LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")


def is_external(target: str) -> bool:
    return bool(re.match(r"^[a-z][a-z0-9+.-]*:", target)) or target.startswith("#")


def in_stage_or_assets(path: Path) -> bool:
    parts = path.relative_to(REPO).parts
    return "assets" in parts or "apps" in parts or in_stage(path)


@pytest.mark.parametrize(
    "path", [p for p in markdown_files() if not in_stage_or_assets(p)], ids=lambda p: p.relative_to(REPO).as_posix()
)
def test_relative_links_resolve(path: Path) -> None:
    text = strip_code(path.read_text(encoding="utf-8"))
    broken = []
    for target in LINK.findall(text):
        if is_external(target):
            continue
        file_part = unquote(target.split("#", 1)[0])
        if not file_part:
            continue
        resolved = (path.parent / file_part).resolve()
        if not resolved.exists():
            broken.append(target)
        elif in_release(path) and resolved.is_relative_to(REPO) and not in_release(resolved):
            broken.append(f"{target} (not in the class zip)")
    assert broken == []


HTML_URL = re.compile(r'\b(?:href|src)="([^"]*)"')
HTML_ID = re.compile(r'\bid="([^"]*)"')
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def test_class_zip_pages_are_html_whose_links_and_anchors_resolve(tmp_path: Path) -> None:
    """release.sh moves courseware/'s contents to the class zip's root and replaces the course's
    Markdown pages with HTML (build_site.py). Build the zip from the files it holds, then check that
    courseware/ is gone, that only the stage and assets folders keep Markdown, and that every relative
    link and anchor in the HTML, and every link in that Markdown, resolves."""
    archive = tmp_path / "class.zip"
    with zipfile.ZipFile(archive, "w") as out:
        for path in repo_files():
            if in_release(path):
                out.write(path, path.relative_to(REPO).as_posix())
    builder = COURSEWARE / "utils" / "build_site.py"
    built = run(["uv", "run", "--quiet", "--script", str(builder), str(archive)], REPO, timeout=600)
    assert built.returncode == 0, built.stderr

    with zipfile.ZipFile(archive) as zipped:
        names = {n for n in zipped.namelist() if not n.endswith("/")}
        texts = {n: zipped.read(n).decode("utf-8") for n in names if n.endswith((".html", ".md"))}
    folders = {"."}
    for name in names:
        parts = name.split("/")[:-1]
        folders.update("/".join(parts[:i]) for i in range(1, len(parts) + 1))
    assert [n for n in names if n.startswith("courseware/")] == []
    assert {"index.html", "activities/index.html", "demos/index.html", "docs/index.html"} <= names
    markdown = [n for n in texts if n.endswith(".md")]
    # The zip's paths are the repo's without courseware/.
    assert [n for n in markdown if not in_stage(COURSEWARE / n) and "/assets/" not in n] == []

    ids = {n: set(HTML_ID.findall(t)) for n, t in texts.items() if n.endswith(".html")}
    broken = []
    for page, text in sorted(texts.items()):
        urls = HTML_URL.findall(text) if page.endswith(".html") else LINK.findall(strip_code(text))
        for url in map(html.unescape, urls):
            if SCHEME.match(url) or url.startswith("/"):
                continue
            path, _, fragment = url.partition("#")
            here = posixpath.dirname(page)
            target = posixpath.normpath(posixpath.join(here, unquote(path))) if path else page
            if target not in names and target not in folders:
                broken.append(f"{page}: {url}")
            elif fragment and target in ids and fragment not in ids[target]:
                broken.append(f"{page}: {url} (no such anchor)")

    # The search results link to these pages and headings.
    with zipfile.ZipFile(archive) as zipped:
        script = zipped.read("site/search-index.js").decode("utf-8")
    entries = json.loads(script.removeprefix("window.AIDLC_SEARCH=").rstrip().removesuffix(";"))
    assert entries
    for _title, url, sections in entries:
        target = unquote(url)
        if target not in ids:
            broken.append(f"search index: {url}")
        broken += [f"search index: {url}#{a}" for _h, a, _t in sections if a and a not in ids.get(target, ())]
    assert broken == []


def test_every_diagram_exists_in_svg_png_and_pdf() -> None:
    diagrams = COURSEWARE / "diagrams"
    stems = {fmt: {p.stem for p in (diagrams / fmt).glob(f"*.{fmt}")} for fmt in ("svg", "png", "pdf")}
    assert stems["svg"], "no diagrams"
    assert stems["svg"] == stems["png"] == stems["pdf"]


def prose_files() -> list[Path]:
    # Spec Kit's generated skills and templates aren't course prose.
    return [p for p in markdown_files() if ".git" not in p.parts and not is_spec_kit_generated(p)]


@pytest.mark.parametrize("path", prose_files(), ids=lambda p: p.relative_to(REPO).as_posix())
def test_no_em_dashes(path: Path) -> None:
    lines = [n for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1) if "—" in line]
    assert lines == [], f"em dash on lines {lines}"


EMOJI = re.compile("[\U0001f300-\U0001faff☀-➿⭐⬆⤴⤵〰〽]")


@pytest.mark.parametrize(
    "path", sorted((COURSEWARE / "slides" / "md").glob("*.md")), ids=lambda p: p.name
)
def test_no_emoji_in_decks(path: Path) -> None:
    found = EMOJI.findall(path.read_text(encoding="utf-8"))
    assert found == []


# Students and instructors have Python and pip, not uv: no course material, lab app, or stage folder
# may run or name a uv command or file. Only the maintainers' tools use uv (the utils/ folders,
# validations/, the Deployment Guide), and Spec Kit's own scripts mention it.
UV_USE = re.compile(r"\buv (?:run|sync|add|lock|export|tool|pip|python)\b|\buv\.lock\b|\buvx\b|astral\.sh")
UV_ALLOWED = (
    COURSEWARE / "utils",
    COURSEWARE / "slides" / "utils",
    COURSEWARE / "outline" / "utils",
    COURSEWARE / "validations",
    COURSEWARE / "instructor" / "DEPLOYMENT-GUIDE.md",
)
UV_TEXT_SUFFIXES = {".md", ".py", ".toml", ".txt", ".yml", ".yaml", ".json", ".diff", ".ps1", ".mjs"}


def course_text_files() -> list[Path]:
    return [
        p
        for p in repo_files()
        if p.is_relative_to(COURSEWARE)
        and p.suffix in UV_TEXT_SUFFIXES
        and not any(p.is_relative_to(allowed) for allowed in UV_ALLOWED)
        and ".specify" not in p.parts
    ]


def test_course_material_never_needs_uv() -> None:
    offenders = []
    for path in course_text_files():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if UV_USE.search(line):
                offenders.append(f"{path.relative_to(REPO).as_posix()}:{number}: {line.strip()}")
    assert offenders == []
