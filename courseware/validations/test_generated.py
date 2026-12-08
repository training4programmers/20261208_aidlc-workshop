"""Gate: the generated PDFs say what their Markdown says, so the class zip never ships one that's
out of date. Each deck's PDF has one page per slide (a title page from the front matter, then one
per `#` or `##` heading), and each page holds the same words as its slide: a deck edited without a
rebuild fails, and so does a slide whose text runs off the page, since Marp clips it and the
clipped words never reach the PDF. The combined PDF is the decks' pages in order, and the outline
and pre-read PDFs hold the same words as their Markdown."""

import re
from collections import Counter
from pathlib import Path

import pytest
from pypdf import PdfReader
from support import COURSEWARE

SLIDES = COURSEWARE / "slides"
OUTLINE = COURSEWARE / "outline"
DECKS = sorted((SLIDES / "md").glob("*.md"))
# Every content slide's footer (COURSE in slides/utils/preprocess.mjs), beside its page number.
FOOTER = "AI-Driven Development Lifecycle"
WORD = re.compile(r"\w+")
REBUILD_DECKS = (
    "rebuild the decks with courseware/slides/utils/convert.ps1 (or convert.sh); words still "
    "missing after a rebuild mean the slide is clipped, so split it"
)
REBUILD_OUTLINE = "rebuild the PDFs with courseware/outline/utils/convert.ps1 (or convert.sh)"


def words(text: str) -> Counter[str]:
    """The words of a text, case ignored: layout, punctuation, and Markdown syntax drop out."""
    return Counter(word.lower() for word in WORD.findall(text))


def split_front_matter(markdown: str) -> tuple[dict[str, str], list[str]]:
    lines = markdown.replace("\r\n", "\n").split("\n")
    if lines[0].strip() != "---":
        return {}, lines
    end = lines.index("---", 1)
    meta = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip("\"'")
    return meta, lines[end + 1 :]


def shown(line: str) -> str:
    """What a rendered line shows: no comments, no images, and a link's text without its target."""
    line = re.sub(r"<!--.*?-->", "", line)
    line = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", line)
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)


def deck_slides(markdown: str) -> list[str]:
    """The text of each page the slide toolchain makes from a deck."""
    meta, lines = split_front_matter(markdown)
    slides = [" ".join(meta.get(key, "") for key in ("title", "subtitle", "author"))]
    fence = False
    for line in lines:
        if line.lstrip().startswith("```"):
            fence = not fence
            continue  # a fence line and its language tag aren't shown
        if not fence and re.match(r"#{1,2} (?!#)", line):
            slides.append(line.lstrip("#").strip())
        else:
            slides[-1] += "\n" + (line if fence else shown(line))
    return slides


def describe(missing: Counter[str], extra: Counter[str]) -> str:
    parts = []
    for label, counter in (("missing", missing), ("extra", extra)):
        if counter:
            listed = sorted(counter)
            more = f" (+{len(listed) - 10} more)" if len(listed) > 10 else ""
            parts.append(f"{label}: {', '.join(listed[:10])}{more}")
    return "; ".join(parts)


@pytest.mark.parametrize("deck", DECKS, ids=lambda p: p.name)
def test_deck_pdf_has_each_slide_on_its_page(deck: Path) -> None:
    pdf_path = SLIDES / "pdf" / f"{deck.stem}.pdf"
    assert pdf_path.exists(), f"no {pdf_path.name}: {REBUILD_DECKS}"
    slides = deck_slides(deck.read_text(encoding="utf-8"))
    pages = PdfReader(pdf_path).pages
    assert len(pages) == len(slides), (
        f"{len(slides)} slides, {len(pages)} PDF pages: {REBUILD_DECKS}"
    )
    problems = []
    for number, (slide, page) in enumerate(zip(slides, pages, strict=True), start=1):
        found = words(page.extract_text())
        expected = words(slide)
        extra = found - expected - words(FOOTER) - Counter({str(number): 1})
        if detail := describe(expected - found, extra):
            problems.append(f"page {number} ({slide.split(chr(10))[0][:60]}): {detail}")
    assert problems == [], f"{REBUILD_DECKS}\n" + "\n".join(problems)


def test_combined_pdf_is_the_decks_in_order() -> None:
    stems = {deck.stem for deck in DECKS}
    combined = [p for p in (SLIDES / "pdf").glob("*.pdf") if p.stem not in stems]
    assert len(combined) == 1, f"expected one combined PDF beside the decks', found {combined}"
    expected = [
        page.extract_text()
        for deck in DECKS
        for page in PdfReader(SLIDES / "pdf" / f"{deck.stem}.pdf").pages
    ]
    found = [page.extract_text() for page in PdfReader(combined[0]).pages]
    assert found == expected, f"{combined[0].name} isn't the decks' pages in order: {REBUILD_DECKS}"


@pytest.mark.parametrize("source", sorted((OUTLINE / "md").glob("*.md")), ids=lambda p: p.name)
def test_outline_pdf_has_its_markdowns_words(source: Path) -> None:
    pdf_path = OUTLINE / "pdf" / f"{source.stem}.pdf"
    assert pdf_path.exists(), f"no {pdf_path.name}: {REBUILD_OUTLINE}"
    _meta, lines = split_front_matter(source.read_text(encoding="utf-8"))  # not printed
    body = "\n".join(shown(line) for line in lines if not line.lstrip().startswith("```"))
    found = words(" ".join(page.extract_text() for page in PdfReader(pdf_path).pages))
    expected = words(body)
    assert found == expected, f"{REBUILD_OUTLINE}: {describe(expected - found, found - expected)}"
