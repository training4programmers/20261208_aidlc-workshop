# Validations

A pytest harness that checks the courseware's own invariants. It works on temporary copies of the lab
apps, so nothing is written into `courseware/`.

## Run it

From the repository root (needs uv, which the maintainers' tools use; students never do). The first run
downloads Python 3.11 and 3.15 if uv doesn't find them, and the apps' packages into plain venvs that
only the venv module and pip make, as students make them:

```powershell
uv run --project courseware/validations pytest courseware/validations
```

One gate at a time:

```powershell
uv run --project courseware/validations pytest courseware/validations/test_chain.py
```

`.github/workflows/validations.yml` runs the same suite on every push and pull request that touches
`courseware/`.

## The gates

| File | Checks |
|---|---|
| `test_apps.py` | Both base apps, installed with pip from `requirements.txt` on Python 3.11: Ruff, the format check, the approved-dependency check, and the tests (42 Payments, 24 Cards); Ruff and the format check still pass with Spec Kit's `.specify/` added; `requirements.txt` pins what `pinning.py` compiles from `pyproject.toml` today; each app is a pip project for Python 3.11 (no `uv.lock`, `.python-version`, or build backend; `requires-python`, Ruff's target, and pytest's `pythonpath` set); no AI customization files in either app; no number anywhere that's a valid card number or IBAN |
| `test_integrity.py` | Four activities and four demos with the agreed slugs, plus the bonus Activity 05, which is one `README.md` and nothing else; each has its READMEs and, per track, three non-empty stage folders (`begin/`, `end/`, `solution/` or `start/`, `live/`, `completed/`); every `assets/` file shown verbatim in a README; every `<track>/<stage>/…` path a README names exists; every terminal block in a demo or activity README holds one command: `py -m venv .venv`, `.venv\Scripts\python -m pip install -r requirements.txt`, or `.venv\Scripts\python -m pytest` or `-m fastapi dev` (the bonus Activity 05's blocks hold only `git` commands or `.venv\Scripts\python -m pytest`); every multi-line `text` block in a track README sits in a **Possible prompt** block; five decks; every chapter in `docs/README.md`; one row per item in each index table (five rows in `activities/README.md`); the class zip (`courseware/utils/release.sh`) leaves out only the files `release-exclude.txt` lists, every one of them a maintainer file, an instructor or coordinator guide, the setup guide, a base app, or a deck's PowerPoint copy, and keeps the course content |
| `test_chain.py` | Each `end/` and `live/` equals its first stage; pair 01 starts from its base app (plus Spec Kit's files in `copilot/`) and each later pair from the previous final stage plus the pair's inputs (Activity 04's `review/` folder, authored in its `solution/` and copied into `begin/`); every `solution/` and `completed/` holds its base app's `requirements.txt`, installs with only the venv module and pip, and passes Ruff, the format check, the dependency check, and the tests on Python 3.11, and the tests on Python 3.15; app files identical across the two tracks; `check_setup.py` names the same oldest Python as `support.py`; the Copilot folders keep `.specify/feature.json` from pair 02's final stage on; the change-request tests fail on the untouched base apps (tests fail, not a collection error); every requirement ID a task cites exists |
| `test_links_and_style.py` | Every relative link and image resolves, and a file in the class zip links only to files in it (Markdown inside the stage folders, `assets/`, and the apps is skipped); the class zip's pages, built with `courseware/utils/build_site.py`: no `courseware/` folder, Markdown only in the stage and `assets/` folders, and every link and anchor in the HTML pages and the search index resolves; every diagram has svg, png, and pdf; no em dashes in any Markdown file; no emoji in the decks; no uv command or file named anywhere in `courseware/` outside the maintainers' `utils/` folders, `validations/`, the Deployment Guide, and Spec Kit's own `.specify/` scripts |
| `test_generated.py` | The generated PDFs match their Markdown: each deck's PDF has one page per slide (the title page, then one per `#` or `##` heading) holding that slide's words, so a PDF older than its deck fails, and so does a clipped slide, whose cut-off words never reach the PDF; the combined PDF is the decks' pages in order; the outline and pre-read PDFs hold their Markdown's words. A failure names the page and the words; rebuild with the folder's `utils/convert.ps1`, and split a slide whose words are still missing |

**Changing an app, a `solution/` or `completed/` file, or a README means re-running the harness (after
`uv run --project courseware/validations python courseware/utils/sync_stages.py` for a stage change)
and keeping it green.** After changing a dependency pin in `pyproject.toml`, first run
`uv run --project courseware/validations python courseware/utils/pin_requirements.py`, which writes
each base app's `requirements.txt` into the app and every final stage built from it.
