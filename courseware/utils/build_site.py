#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "markdown-it-py==4.3.0",
#     "mdit-py-plugins==0.7.0",
#     "pygments==2.21.0",
# ]
#
# [tool.uv]
# exclude-newer = "2026-11-29T00:00:00Z"
# ///
"""Lay out the class zip for students: the course at its root, its pages as HTML for reading offline.

release.sh runs it on the zip it has just built from the repo. What the repo keeps in courseware/
moves up to the zip's root, beside README.md's index.html, so the class folder holds activities/,
demos/, docs/, and the rest directly. Every Markdown page outside the stage folders and the assets
folders becomes an HTML page in its folder: README.md becomes index.html, any other page <name>.html,
and the Markdown leaves the zip (it stays in the class repo, where GitHub shows it). The stage folders
keep their Markdown: they're the lab repositories students and assistants work in. A folder that other
pages link to but that has no README gets an index.html listing its pages.

A link to another page points at that page's HTML, a link to a folder at the folder's index.html (a
stage folder has none, so the link opens the folder itself), and a link to anything else (images,
PDFs, lab files) at that file where it now sits, so the pages work from the extracted class folder
with no network. The root index.html opens the course.

Rendering follows GitHub's: CommonMark with raw HTML (the <details> blocks), tables, strikethrough,
task lists, and heading ids made the way GitHub makes them, so the anchors the Markdown links to
exist. Code is highlighted here, with Pygments, and each block wraps and has a Copy button. Every page
has a menu of the course, a list of its own headings, and a search box over every page, run in the
browser from an index built here. The CSS, script, and search index are in site/.

Usage:
    uv run --script courseware/utils/build_site.py <class.zip> [--source "main at abc1234"]
"""

import argparse
import copy
import html
import json
import os
import posixpath
import re
import sys
import zipfile
from dataclasses import dataclass, field
from urllib.parse import quote, unquote

from markdown_it import MarkdownIt
from markdown_it.token import Token
from mdit_py_plugins.front_matter import front_matter_plugin
from mdit_py_plugins.tasklists import tasklists_plugin
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound

COURSE = "AI-Driven Development Lifecycle (AIDLC)"
LIFT = "courseware/"  # the repo folder whose contents sit at the zip's root
SITE = "site"  # where the pages' CSS, script, and search index go
# The menu, in order: each item's label, the page it opens, and the folder whose pages it lists
# under it ("" for a single page). A page no item lists stays reachable by its links and by search.
SECTIONS = (
    ("Home", "README.md", ""),
    ("Outline", "courseware/outline/md/AIDLC_Workshop_Outline.md", ""),
    ("Docs", "courseware/docs/README.md", "courseware/docs"),
    ("Slides", "courseware/slides/README.md", "courseware/slides"),
    ("Demos", "courseware/demos/README.md", "courseware/demos"),
    ("Activities", "courseware/activities/README.md", "courseware/activities"),
)
STAGE = re.compile(
    r"^courseware/(activities|demos)/[^/]+/(kiro|copilot)/"
    r"(begin|end|solution|start|live|completed)/"
)
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
RAW_URL = re.compile(r'(\b(?:href|src)\s*=\s*")([^"]*)(")', re.IGNORECASE)
TITLE = re.compile(r"^title:\s*(.+?)\s*$", re.MULTILINE)


@dataclass
class Page:
    source: str  # the Markdown file, or the folder a generated page lists
    out: str  # the HTML file
    title: str
    tokens: list[Token] = field(default_factory=list)
    headings: list[tuple[int, str, str]] = field(default_factory=list)  # (level, id, text)


def is_page(name: str) -> bool:
    """Whether the zip entry name is a course page: Markdown outside the stage and assets folders."""
    return name.endswith(".md") and not STAGE.match(name) and "/assets/" not in f"/{name}"


def placed(name: str) -> str:
    """Where a repo path sits in the zip: what's under courseware/ moves up to the root."""
    return name.removeprefix(LIFT)


def html_name(page: str) -> str:
    """Where a page's HTML sits in the zip."""
    folder, file = posixpath.split(page)
    return placed(posixpath.join(folder, "index.html" if file == "README.md" else file[:-3] + ".html"))


def slug(text: str) -> str:
    """A heading's id as GitHub makes it: lowercase, punctuation dropped, each space a hyphen."""
    return "".join(ch for ch in text.lower() if ch.isalnum() or ch in "-_ ").replace(" ", "-")


def relative(target: str, page_out: str) -> str:
    return quote(posixpath.relpath(target, posixpath.dirname(page_out) or "."))


def root_of(page_out: str) -> str:
    up = posixpath.relpath(".", posixpath.dirname(page_out) or ".")
    return "" if up == "." else up + "/"


def inline_text(token: Token) -> str:
    parts = []
    for child in token.children or []:
        if child.type in ("text", "code_inline"):
            parts.append(child.content)
        elif child.type in ("softbreak", "hardbreak"):
            parts.append(" ")
    return "".join(parts)


def code_html(code: str, language: str, _attrs) -> str:
    """Highlighted code for markdown-it; empty for plain text, which markdown-it then escapes."""
    try:
        lexer = get_lexer_by_name(language) if language and language != "text" else None
    except ClassNotFound:
        lexer = None
    return highlight(code, lexer, HtmlFormatter(nowrap=True)) if lexer else ""


def parse(md: MarkdownIt, name: str, source: str) -> Page:
    """A page's tokens, with GitHub's heading ids, and its title: its one h1, or, for a page with
    none or several (a deck, whose h1s are section dividers), its front matter's title."""
    tokens = md.parse(source)
    front_title = None
    seen: dict[str, int] = {}
    headings = []
    for index, token in enumerate(tokens):
        if token.type == "front_matter" and (match := TITLE.search(token.content)):
            front_title = match.group(1).strip("\"'")
        if token.type == "heading_open":
            text = inline_text(tokens[index + 1])
            base = slug(text)
            count = seen.get(base, 0)
            seen[base] = count + 1
            anchor = base if count == 0 else f"{base}-{count}"
            token.attrSet("id", anchor)
            headings.append((int(token.tag[1]), anchor, text))
    h1s = [text for level, _anchor, text in headings if level == 1]
    title = h1s[0] if len(h1s) == 1 else front_title or (h1s[0] if h1s else posixpath.basename(name))
    return Page(name, html_name(name), title, tokens, headings)


class Site:
    def __init__(self, sources: dict[str, str], names: set[str], built: str) -> None:
        md = MarkdownIt("commonmark", {"html": True, "highlight": code_html})
        self.md = md.enable(["table", "strikethrough"]).use(front_matter_plugin).use(tasklists_plugin)
        self.built = built
        self.names = names
        self.pages = {name: parse(self.md, name, text) for name, text in sources.items()}
        self.folders = {"."}
        for name in names:
            parts = name.split("/")[:-1]
            self.folders.update("/".join(parts[:i]) for i in range(1, len(parts) + 1))
        self.folder_pages = self.make_folder_pages()
        self.tree = self.make_tree()

    # Links

    def resolve(self, url: str, page: str) -> tuple[str, str, str] | None:
        """The zip path a relative link in page points at, with its '#' and fragment."""
        if not url or SCHEME.match(url) or url.startswith(("#", "/")):
            return None
        path, hash_mark, fragment = url.partition("#")
        if not path:
            return None
        return posixpath.normpath(posixpath.join(posixpath.dirname(page), unquote(path))), hash_mark, fragment

    def html_for(self, target: str) -> str | None:
        """The HTML page a page or folder path opens, if any."""
        if target in self.pages:
            return self.pages[target].out
        if target in self.folders:
            readme = "README.md" if target == "." else f"{target}/README.md"
            if readme in self.pages:
                return self.pages[readme].out
            if target in self.folder_pages:
                return self.folder_pages[target].out
        return None

    def rewrite(self, url: str, page: Page) -> str:
        resolved = self.resolve(url, page.source)
        if resolved is None:
            return url
        target, hash_mark, fragment = resolved
        out = self.html_for(target)
        if out is not None:
            return relative(out, page.out) + hash_mark + fragment
        if target in self.names or target in self.folders:
            slash = "/" if url.partition("#")[0].endswith("/") else ""
            return relative(placed(target), page.out) + slash + hash_mark + fragment
        return url

    # Pages for linked folders that have no README, such as the docs' module folders

    def make_folder_pages(self) -> dict[str, Page]:
        labels: dict[str, list[tuple[int, str]]] = {}
        for page in self.pages.values():
            for token in page.tokens:
                children = token.children or []
                for index, child in enumerate(children):
                    if child.type != "link_open":
                        continue
                    resolved = self.resolve(str(child.attrGet("href")), page.source)
                    if resolved is None or resolved[0] not in self.folders:
                        continue
                    folder = resolved[0]
                    text = []
                    for following in children[index + 1 :]:
                        if following.type == "link_close":
                            break
                        if following.type in ("text", "code_inline"):
                            text.append(following.content)
                    # The parent folder's README names its subfolders best.
                    rank = 0 if posixpath.dirname(page.source) == posixpath.dirname(folder) else 1
                    labels.setdefault(folder, []).append((rank, "".join(text)))
        made = {}
        for folder, found in labels.items():
            readme = f"{folder}/README.md"
            listed = self.pages_in(folder)
            if readme not in self.pages and listed:
                label = min(found)[1] or folder.rsplit("/", 1)[-1]
                made[folder] = Page(folder, placed(f"{folder}/index.html"), label)
        return made

    def pages_in(self, folder: str) -> list[Page]:
        """The pages directly in folder by name, an activity's Kiro track before its Copilot track."""
        found = [p for p in self.pages.values() if posixpath.dirname(p.source) == folder]
        return sorted(found, key=lambda p: (posixpath.basename(p.source) != "README-kiro.md", p.source))

    # The menu

    def make_tree(self) -> list[dict]:
        def leaf(page: Page, strip: str = "") -> dict:
            label = page.title
            if strip and label.startswith(strip) and label != strip:
                label = label[len(strip) :].strip().strip("()").strip() or page.title
            return {"label": label, "out": page.out, "children": []}

        def subfolders(folder: str) -> list[str]:
            depth = folder.count("/") + 1
            return sorted(
                f
                for f in self.folders
                if f.startswith(folder + "/") and f.count("/") == depth and self.pages_under(f)
            )

        tree = []
        for label, readme, folder in SECTIONS:
            if readme and readme not in self.pages:
                continue
            node = {"label": label, "out": self.pages[readme].out if readme else None, "children": []}
            if folder:
                kids = [leaf(p) for p in self.pages_in(folder) if not p.source.endswith("README.md")]
                for sub in subfolders(folder):
                    sub_readme = f"{sub}/README.md"
                    inside = self.pages_in(sub)
                    if sub.endswith("/md"):
                        kids += [leaf(p) for p in inside]
                    elif sub_readme in self.pages:
                        title = self.pages[sub_readme].title
                        rest = [leaf(p, title) for p in inside if p.source != sub_readme]
                        kids.append({"label": title, "out": self.pages[sub_readme].out, "children": rest})
                    else:
                        own = self.folder_pages.get(sub)
                        kids.append(
                            {
                                "label": own.title if own else sub.rsplit("/", 1)[-1],
                                "out": own.out if own else None,
                                "children": [leaf(p) for p in inside],
                            }
                        )
                node["children"] = kids
            if node["out"] or node["children"]:
                tree.append(node)
        return tree

    def pages_under(self, folder: str) -> bool:
        return any(p.source.startswith(folder + "/") for p in self.pages.values())

    def menu(self, page_out: str) -> str:
        def holds(node: dict) -> bool:
            return node["out"] == page_out or any(holds(c) for c in node["children"])

        def item(node: dict) -> str:
            label = html.escape(node["label"])
            if node["out"]:
                current = ' aria-current="page"' if node["out"] == page_out else ""
                link = f'<a href="{relative(node["out"], page_out)}"{current}>{label}</a>'
            else:
                link = f"<span>{label}</span>"
            if not node["children"]:
                return f"<li>{link}</li>"
            opened = " open" if holds(node) else ""
            inner = "".join(item(c) for c in node["children"])
            return f"<li><details{opened}><summary>{link}</summary><ul>{inner}</ul></details></li>"

        return "<ul>" + "".join(item(n) for n in self.tree) + "</ul>"

    # Pages

    def body(self, page: Page) -> str:
        if not page.tokens:  # a generated folder page
            items = "".join(
                f'<li><a href="{relative(p.out, page.out)}">{html.escape(p.title)}</a></li>'
                for p in self.pages_in(page.source)
            )
            return f'<h1 id="{slug(page.title)}">{html.escape(page.title)}</h1>\n<ul>{items}</ul>\n'
        for token in walk(page.tokens):
            if token.type == "link_open":
                token.attrSet("href", self.rewrite(str(token.attrGet("href")), page))
            elif token.type == "image":
                token.attrSet("src", self.rewrite(str(token.attrGet("src")), page))
            elif token.type in ("html_block", "html_inline"):
                token.content = RAW_URL.sub(
                    lambda m: m.group(1) + self.rewrite(m.group(2), page) + m.group(3), token.content
                )
        return self.md.renderer.render(page.tokens, self.md.options, {})

    def contents(self, page: Page) -> str:
        entries = [(level, anchor, text) for level, anchor, text in page.headings if level in (2, 3)]
        if len(entries) < 2:
            return ""
        items = "".join(
            f'<li class="h{level}"><a href="#{anchor}">{html.escape(text)}</a></li>'
            for level, anchor, text in entries
        )
        return f'<nav class="contents" aria-label="On this page"><p>On this page</p><ul>{items}</ul></nav>'

    def document(self, page: Page) -> str:
        root = root_of(page.out)
        where = f"<code>{html.escape(page.source)}</code>" if page.tokens else "this folder's pages"
        built = f", {html.escape(self.built)}" if self.built else ""
        title = page.title if page.out == "index.html" else f"{page.title} · AIDLC"
        return PAGE.format(
            title=html.escape(title),
            root=root,
            site=f"{root}{SITE}",
            course=html.escape(COURSE),
            menu=self.menu(page.out),
            body=self.body(page),
            footer=f"Built from {where}{built}.",
            contents=self.contents(page),
        )

    def search_index(self) -> str:
        entries = []
        for page in sorted(self.pages.values(), key=lambda p: p.out):
            sections: list[list] = [[page.title, "", []]]
            tokens = page.tokens
            for index, token in enumerate(tokens):
                if token.type == "heading_open" and token.tag in ("h2", "h3"):
                    sections.append([inline_text(tokens[index + 1]), token.attrGet("id"), []])
                elif token.type == "inline":
                    opener = tokens[index - 1] if index else None
                    if not (opener and opener.type == "heading_open" and opener.tag in ("h1", "h2", "h3")):
                        sections[-1][2].append(inline_text(token))
                elif token.type in ("fence", "code_block"):
                    sections[-1][2].append(token.content)
            cleaned = [[h, a, " ".join(" ".join(parts).split())] for h, a, parts in sections]
            entries.append([page.title, quote(page.out), [s for s in cleaned if s[1] or s[2]]])
        data = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
        return f"window.AIDLC_SEARCH={data};\n"

    def files(self) -> dict[str, str]:
        """Every file the site adds to the zip, by its path there."""
        out = {page.out: self.document(page) for page in self.pages.values()}
        out.update({page.out: self.document(page) for page in self.folder_pages.values()})
        out[f"{SITE}/site.css"] = CSS + code_css()
        out[f"{SITE}/site.js"] = SCRIPT
        out[f"{SITE}/search-index.js"] = self.search_index()
        return out


def walk(tokens):
    for token in tokens:
        yield token
        if token.children:
            yield from walk(token.children)


def code_css() -> str:
    """Pygments' colors for the highlighted code, light and dark."""

    def rules(style: str) -> str:
        defs = HtmlFormatter(style=style, nobackground=True).get_style_defs("pre code")
        skip = ("pre code .err", "pre code .hll")  # no red boxes where a lexer gives up
        return "\n".join(
            line for line in defs.splitlines() if line.startswith("pre code ") and not line.startswith(skip)
        )

    # In dark mode, clear the light colors first, so a token the dark style leaves alone isn't light.
    reset = "pre code [class] { color: inherit; font-weight: inherit; font-style: inherit; }"
    return f"{rules('default')}\n@media (prefers-color-scheme: dark) {{\n{reset}\n{rules('github-dark')}\n}}\n"


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{site}/site.css">
</head>
<body>
<header class="site">
<button class="menu" type="button" aria-controls="menu" aria-expanded="false">Menu</button>
<a class="home" href="{root}index.html">{course}</a>
<div class="search" role="search">
<input type="search" placeholder="Search the course (press /)" aria-label="Search the course" autocomplete="off" data-src="{site}/search-index.js" data-root="{root}">
<div class="results" hidden></div>
</div>
</header>
<div class="layout">
<nav class="menu" id="menu" aria-label="Course pages">{menu}</nav>
<main>
{body}<footer class="page">{footer}</footer>
</main>
{contents}
</div>
<script src="{site}/site.js"></script>
</body>
</html>
"""

CSS = """:root { color-scheme: light dark; --fg: #1f2328; --muted: #59636e; --bg: #ffffff;
  --subtle: #f6f8fa; --border: #d1d9e0; --link: #0969da; --current: #ddf4ff; --mark: #fff8c5;
  --header: 3.5rem; }
@media (prefers-color-scheme: dark) { :root { --fg: #e6edf3; --muted: #9198a1; --bg: #0d1117;
  --subtle: #151b23; --border: #3d444d; --link: #4493f8; --current: #1c2d41; --mark: #5c4b00; } }
* { box-sizing: border-box; }
html { scroll-padding-top: calc(var(--header) + 1rem); }
body { margin: 0; background: var(--bg); color: var(--fg); font: 16px/1.6 -apple-system,
  BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif; }
a { color: var(--link); }

header.site { position: sticky; top: 0; z-index: 10; display: flex; align-items: center; gap: 1rem;
  height: var(--header); padding: 0 1.25rem; background: var(--subtle);
  border-bottom: 1px solid var(--border); }
header.site .home { min-width: 0; overflow: hidden; color: var(--fg); font-weight: 600;
  text-decoration: none; white-space: nowrap; text-overflow: ellipsis; }
header.site button.menu { display: none; padding: 0.35rem 0.7rem; font: inherit; font-size: 0.9rem;
  color: var(--fg); background: var(--bg); border: 1px solid var(--border); border-radius: 6px;
  cursor: pointer; }
.search { position: relative; flex: 0 1 26rem; margin-left: auto; }
.search input { width: 100%; padding: 0.4rem 0.75rem; font: inherit; font-size: 0.9rem;
  color: var(--fg); background: var(--bg); border: 1px solid var(--border); border-radius: 6px; }
.results { position: absolute; top: calc(100% + 0.4rem); right: 0; width: min(38rem, 92vw);
  max-height: 70vh; overflow-y: auto; background: var(--bg); border: 1px solid var(--border);
  border-radius: 8px; box-shadow: 0 8px 24px rgb(0 0 0 / 0.25); }
.results a { display: block; padding: 0.6rem 0.9rem; color: var(--fg); text-decoration: none;
  border-bottom: 1px solid var(--border); }
.results a:hover, .results a.active { background: var(--current); }
.results .where { display: block; font-size: 0.9rem; font-weight: 600; }
.results .snippet { display: block; color: var(--muted); font-size: 0.85rem; }
.results mark { color: inherit; background: var(--mark); }
.results p { margin: 0; padding: 0.75rem 0.9rem; color: var(--muted); }

.layout { display: grid; grid-template-columns: 17rem minmax(0, 1fr) 14rem; gap: 2.5rem;
  max-width: 94rem; margin: 0 auto; padding: 0 1.25rem; }
nav.menu, nav.contents { position: sticky; top: var(--header); align-self: start;
  max-height: calc(100vh - var(--header)); overflow-y: auto; padding: 1.5rem 0; }
nav.menu { font-size: 0.9rem; }
nav.menu ul, nav.contents ul { margin: 0; padding: 0; list-style: none; }
nav.menu ul ul { margin-left: 0.45rem; padding-left: 0.7rem; border-left: 1px solid var(--border); }
nav.menu > ul > li { margin-bottom: 0.25rem; }
nav.menu li { padding: 0.1rem 0; }
nav.menu a, nav.menu span { padding: 0.1rem 0.3rem; color: var(--fg); text-decoration: none;
  border-radius: 4px; }
nav.menu > ul > li > a, nav.menu > ul > li > details > summary > * { font-weight: 600; }
nav.menu a:hover { color: var(--link); }
nav.menu a[aria-current="page"] { color: var(--link); background: var(--current); font-weight: 600; }
nav.menu summary { cursor: pointer; }
nav.contents { font-size: 0.85rem; }
nav.contents p { margin: 0 0 0.4rem; font-weight: 600; }
nav.contents li.h3 { padding-left: 0.8rem; }
nav.contents a { display: block; padding: 0.15rem 0; color: var(--muted); text-decoration: none; }
nav.contents a:hover { color: var(--link); }

main { min-width: 0; padding: 2rem 0 1rem; }
footer.page { margin-top: 3rem; padding-top: 1rem; color: var(--muted); font-size: 0.85rem;
  border-top: 1px solid var(--border); }
h1, h2, h3, h4, h5, h6 { line-height: 1.25; margin: 1.5em 0 0.75em; }
h1, h2 { padding-bottom: 0.3em; border-bottom: 1px solid var(--border); }
h1 { font-size: 2em; margin-top: 0; }
h2 { font-size: 1.5em; }
h3 { font-size: 1.25em; }
img { max-width: 100%; }
code, pre { font-family: ui-monospace, SFMono-Regular, "Cascadia Mono", Consolas, monospace; }
code { font-size: 85%; padding: 0.2em 0.4em; background: var(--subtle); border-radius: 6px; }
pre { position: relative; padding: 1rem 5rem 1rem 1rem; line-height: 1.45; white-space: pre-wrap;
  overflow-wrap: anywhere; background: var(--subtle); border: 1px solid var(--border);
  border-radius: 6px; }
pre code { padding: 0; background: none; }
pre button.copy { position: absolute; top: 0.5rem; right: 0.5rem; padding: 0.3rem 0.6rem;
  font: 12px/1.2 inherit; color: var(--fg); background: var(--bg); cursor: pointer;
  border: 1px solid var(--border); border-radius: 6px; }
table { display: block; max-width: 100%; overflow-x: auto; border-collapse: collapse; }
th, td { padding: 0.4rem 0.8rem; border: 1px solid var(--border); }
th, tr:nth-child(2n) { background: var(--subtle); }
blockquote { margin: 0; padding: 0 1em; color: var(--muted); border-left: 0.25em solid var(--border); }
hr { margin: 2rem 0; border: 0; border-top: 1px solid var(--border); }
details { margin: 1rem 0; padding: 0.5rem 1rem; border: 1px solid var(--border); border-radius: 6px; }
details > summary { font-weight: 600; cursor: pointer; }
details[open] > summary { margin-bottom: 0.5rem; }
nav.menu details { margin: 0; padding: 0; border: 0; }
nav.menu details > summary { font-weight: normal; }
nav.menu details[open] > summary { margin-bottom: 0; }
li.task-list-item { list-style: none; }
li.task-list-item input { margin: 0 0.4em 0 -1.4em; }

@media (max-width: 1200px) { .layout { grid-template-columns: 16rem minmax(0, 1fr); }
  nav.contents { display: none; } }
@media (max-width: 860px) {
  .layout { display: block; }
  header.site button.menu { display: inline-block; }
  nav.menu { position: fixed; top: var(--header); left: 0; z-index: 9; width: min(20rem, 85vw);
    height: calc(100vh - var(--header)); max-height: none; padding: 1rem; background: var(--bg);
    border-right: 1px solid var(--border); transform: translateX(-100%); transition: transform 0.2s; }
  body.menu-open nav.menu { transform: none; }
  .search { flex: 1 1 auto; }
}
@media print { header.site, nav.menu, nav.contents, pre button.copy { display: none; }
  .layout { display: block; } pre { padding-right: 1rem; } }
"""

SCRIPT = r"""(() => {
  // A Copy button on every code block.
  for (const pre of document.querySelectorAll("main pre")) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy";
    button.textContent = "Copy";
    button.addEventListener("click", async () => {
      const text = (pre.querySelector("code") || pre).textContent.replace(/\n$/, "");
      try {
        await navigator.clipboard.writeText(text);
      } catch {
        const area = document.createElement("textarea");
        area.value = text;
        document.body.append(area);
        area.select();
        document.execCommand("copy");
        area.remove();
      }
      button.textContent = "Copied";
      setTimeout(() => { button.textContent = "Copy"; }, 1500);
    });
    pre.append(button);
  }

  // The menu: a toggle on narrow screens, and the current page scrolled into view.
  const toggle = document.querySelector("header.site button.menu");
  const menu = document.getElementById("menu");
  toggle.addEventListener("click", () => {
    const open = document.body.classList.toggle("menu-open");
    toggle.setAttribute("aria-expanded", String(open));
  });
  const current = menu.querySelector("[aria-current]");
  if (current) menu.scrollTop = current.offsetTop - menu.clientHeight / 3;

  // Search, over an index loaded the first time it's used.
  const input = document.querySelector(".search input");
  const panel = document.querySelector(".search .results");
  const root = input.dataset.root;
  let loading = null;
  const load = () => {
    if (window.AIDLC_SEARCH) return Promise.resolve();
    loading ??= new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = input.dataset.src;
      script.onload = resolve;
      script.onerror = reject;
      document.head.append(script);
    });
    return loading;
  };
  const escape = (text) => text.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const pattern = (terms) => new RegExp(terms.map((t) => t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|"), "gi");
  const marked = (text, re) => {
    let out = "";
    let last = 0;
    for (const m of text.matchAll(re)) {
      out += escape(text.slice(last, m.index)) + "<mark>" + escape(m[0]) + "</mark>";
      last = m.index + m[0].length;
    }
    return out + escape(text.slice(last));
  };
  const find = (terms) => {
    const results = [];
    for (const [title, url, sections] of window.AIDLC_SEARCH) {
      const inTitle = terms.every((t) => title.toLowerCase().includes(t));
      sections.forEach(([heading, id, text], index) => {
        const head = heading.toLowerCase();
        const body = text.toLowerCase();
        const here = terms.every((t) => head.includes(t) || body.includes(t));
        if (!here && !(inTitle && index === 0)) return;
        let score = inTitle && index === 0 ? 50 : 0;
        for (const t of terms) {
          if (head.includes(t)) score += 10;
          score += Math.min(body.split(t).length - 1, 5);
        }
        results.push({ title, url, heading, id, text, score });
      });
    }
    return results.sort((a, b) => b.score - a.score).slice(0, 30);
  };
  const snippet = (text, terms) => {
    const low = text.toLowerCase();
    const at = Math.min(...terms.map((t) => low.indexOf(t)).filter((i) => i >= 0), text.length);
    let start = Math.max(0, at - 60);
    if (start) start = text.indexOf(" ", start) + 1 || start;
    let end = Math.min(text.length, start + 200);
    if (end < text.length) end = text.lastIndexOf(" ", end) > at ? text.lastIndexOf(" ", end) : end;
    return (start ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
  };
  const show = () => {
    const query = input.value.trim();
    const terms = query.toLowerCase().split(/\s+/).filter(Boolean);
    if (!terms.length) { panel.hidden = true; return; }
    const re = pattern(terms);
    const results = find(terms);
    panel.innerHTML = results.length
      ? results.map((r, i) => {
          const where = escape(r.title) + (r.id ? " › " + escape(r.heading) : "");
          const href = root + r.url + (r.id ? "#" + r.id : "");
          return `<a href="${href}"${i ? "" : ' class="active"'}><span class="where">${where}</span>`
            + `<span class="snippet">${marked(snippet(r.text, terms), re)}</span></a>`;
        }).join("")
      : `<p>No pages match “${escape(query)}”.</p>`;
    panel.hidden = false;
  };
  const move = (step) => {
    const links = [...panel.querySelectorAll("a")];
    if (!links.length) return;
    const now = links.findIndex((a) => a.classList.contains("active"));
    const next = links[(now + step + links.length) % links.length];
    links.forEach((a) => a.classList.toggle("active", a === next));
    next.scrollIntoView({ block: "nearest" });
  };
  input.addEventListener("focus", () => { load(); });
  input.addEventListener("input", () => { load().then(show); });
  input.addEventListener("keydown", (event) => {
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      move(event.key === "ArrowDown" ? 1 : -1);
    } else if (event.key === "Enter") {
      panel.querySelector("a.active")?.click();
    } else if (event.key === "Escape") {
      panel.hidden = true;
      input.blur();
    }
  });
  panel.addEventListener("click", () => { panel.hidden = true; });
  document.addEventListener("click", (event) => {
    if (!event.target.closest(".search")) panel.hidden = true;
  });
  document.addEventListener("keydown", (event) => {
    const typing = event.target.closest("input, textarea, select");
    if (event.key === "/" && !typing) {
      event.preventDefault();
      input.focus();
    }
  });
})();
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Replace the course pages with HTML pages.")
    parser.add_argument("zip", help="the class zip, changed in place")
    parser.add_argument("--source", default="", help='what it was built from, e.g. "main at abc1234"')
    args = parser.parse_args()

    with zipfile.ZipFile(args.zip) as archive:
        entries = [info for info in archive.infolist() if not info.is_dir()]
        names = {info.filename for info in entries}
        sources = {n: archive.read(n).decode("utf-8") for n in sorted(names) if is_page(n)}
    if "README.md" not in sources:
        sys.exit(f"build_site: {args.zip} has no README.md at its root")
    site = Site(sources, names, args.source)
    files = site.files()
    kept = {placed(n) for n in names if n not in sources}
    clashes = sorted(kept & set(files))
    if len({placed(n) for n in names}) < len(names):
        clashes.append(f"{LIFT} and the root hold the same name")
    if clashes:
        sys.exit(f"build_site: clashing paths: {', '.join(clashes)}")

    stamp = next(info.date_time for info in entries if info.filename == "README.md")
    rewritten = f"{args.zip}.tmp"
    with zipfile.ZipFile(args.zip) as archive, zipfile.ZipFile(rewritten, "w") as out:
        out.comment = archive.comment
        for info in archive.infolist():
            if info.filename in sources or not placed(info.filename):
                continue  # a page (replaced by its HTML), or courseware/ itself
            data = archive.read(info)
            moved = copy.copy(info)
            moved.filename = moved.orig_filename = placed(info.filename)
            out.writestr(moved, data)
        for name, text in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=stamp)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            out.writestr(info, text)
    os.replace(rewritten, args.zip)
    print(f"{args.zip}: {len(sources)} Markdown pages replaced with HTML; open index.html")


if __name__ == "__main__":
    main()
