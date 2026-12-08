# Your Lab Environment: Two Tools, Two Apps, One Change Request

## Introduction

This workshop runs on your own Windows machine, in the AI coding tool you already use: **Kiro**, or **VS Code with GitHub Copilot and GitHub Spec Kit**. Over the day you take one change request through requirements, design, tasks, and implementation on a small Payments service, then review the change and draft its pull request description. The instructor shows each stage first on a second app, a Cards service, running both tools side by side. The Kiro track uses the Kiro IDE; the Kiro for VS Code extension isn't covered.

You use this setup from [Demo 01](../../demos/01-orient-the-assistant/) and [Activity 01](../../activities/01-orient-the-assistant/) on.

---

## Two Tracks, One Method

Every activity has a Kiro track and a Copilot track. Both teach the same method; what differs is the files each tool reads and writes at each stage.

| Stage | Kiro | GitHub Copilot + Spec Kit |
|---|---|---|
| Context (Module 1) | steering files in `.kiro/steering/` | `.github/copilot-instructions.md` and a Spec Kit constitution |
| Requirements and design (Module 2) | a Feature spec: `requirements.md`, then `design.md` | `/speckit-specify`, `/speckit-clarify`, `/speckit-plan` |
| Tasks and implementation (Module 3) | `tasks.md`, each task run on its own | `/speckit-tasks`, then `/speckit-implement` one task at a time |
| Self-review (Module 4) | a review in Kiro chat, and a pull request description that links the spec files | a review in Copilot's **Ask**, and a description that links the Spec Kit files |
| Permission setting all day | **Supervised** | **Manual** |

**Spec Kit** is GitHub's open-source toolkit for spec-driven development. Its CLI, `specify`, installs a set of skills into a repository, and you run them in Copilot chat as `/speckit-<command>`. The course uses version 1.4.0. You don't install or run the CLI: the Copilot track's folders already hold its output, `.github/skills/` and `.specify/`, from Activity 01 on. The skills run Spec Kit's helper scripts with the folder's own Python, `.venv\Scripts\python.exe`, which the folder's [setup commands](#commands) create. The `copilot` folders also work in PyCharm with GitHub Copilot, where the track README's VS Code labels differ. If the `/speckit-*` commands don't appear there, turn on Agent Skills under **Settings > GitHub Copilot > Chat > Agent**; with a Business or Enterprise seat, the organization's **Editor preview features** policy must also allow them. [Specs with Spec Kit and GitHub Copilot](../module-02-spec-driven-development/04-specs-with-spec-kit.md) shows how a team adds Spec Kit to its own repository.

Each activity folder has a shared `README.md` plus `README-kiro.md` and `README-copilot.md`. Follow the one for your tool. The docs, decks, and demos cover both tools at every stage.

---

## Two Apps with the Same Shape

| | **Payments service** | **Cards service** |
|---|---|---|
| Used in | the activities (your work) | the demos (the instructor's work) |
| Package | `src/payments/` | `src/cards/` |
| Domain | customer accounts, payments, a double-entry ledger, per-tier payment rules | debit cards, authorization decisions, per-tier caps, blocked merchant categories |
| Change request | CR-2048: Daily outbound transfer limit | CR-311: Freeze and unfreeze a card |

Both are FastAPI services for Python 3.11 or later, built on Pydantic v2 and SQLAlchemy 2.1 over SQLite, tested with pytest and linted with Ruff, with every package pinned in a committed `requirements.txt` and installed with pip. The course doesn't teach Python or FastAPI; the assistant writes most of the code, and you judge it against the project's own rules.

The code is layered the same way in both apps:

```text
api/                HTTP: routers, schemas, problem+json errors; no business rules
  services/         business logic; one service owns each transaction
    repositories/   queries and inserts; never commit
      models.py     SQLAlchemy tables
domain/             money formatting and the service errors
config.py           settings, including the per-tier policy
clock.py            the injected clock, the only source of the current time
audit.py            records an audit event in the caller's transaction
seed.py             synthetic data for local runs and tests
```

Around the code, each app carries what a service in a regulated team carries:

- **`docs/ARCHITECTURE.md`**: the request flow, the rules table, and the data model.
- **`docs/adr/0001` to `0004`**: four architecture decision records (ADRs): money in integer minor units, problem details for every error, an audit event for every state change, and an injected UTC clock. Every design in the course must conform to them.
- **`tests/`**, including `tests/test_conventions.py`, which checks the ADR rules that can be checked mechanically.
- **`.github/workflows/ci.yml`**: Ruff, the format check, pytest, and the approved-dependency check on every pull request.
- **`.github/pull_request_template.md`**: the change-request link, spec links, an AI-assistance disclosure, and a review checklist.
- **`dependency-policy.toml`** with `scripts/check_dependencies.py`: every direct dependency must be listed with its license and an approval reference, or CI fails.

The base apps have no AI customization files: no `.github/copilot-instructions.md`, `AGENTS.md`, or `.kiro/`. Activity 01's Copilot folders add only Spec Kit's files, whose constitution is still a blank template. You write the context files in Activity 01.

---

## The Class Files

Everything you work in comes from the class repo, a private repository in the `training4programmers` organization. You need a GitHub account with read access to it, and nothing else on GitHub. In block 0 the instructor guides setup, which puts the class files in `$HOME\aidlc-class`: the course materials and the lab folders, without the files the course's maintainers use to build and check the course. As the course moves on, you open each demo's or activity's folder there directly in your tool.

Each activity folder under `$HOME\aidlc-class\activities\` holds three copies of the Payments service for each track, in `kiro` and `copilot`:

| Folder | What it holds |
|---|---|
| `<track>\begin` | the service where the activity starts: the previous activity's `solution` |
| `<track>\end` | a copy of `begin`, where you work |
| `<track>\solution` | one good answer: the same folder at the end of the activity |

To start an activity, choose **File > Open Folder** in Kiro or VS Code, open that activity's `end` folder for your track (for example, `$HOME\aidlc-class\activities\01-orient-the-assistant\kiro\end`), and trust it.

**Open only one `end` folder (or a demo's `live` folder), never `$HOME\aidlc-class` itself or any folder above a stage folder.** An assistant reads everything in the open folder, including the solutions. Read the activity instructions, and later the solutions, in a browser: from `$HOME\aidlc-class\index.html` or on GitHub.com.

Each demo has its own folders under `$HOME\aidlc-class\demos\<demo>\`: `kiro\live` and `copilot\live`, where the instructor runs it, and `completed`, where it ends. To follow a demo in your tool, open that demo's `live` folder and run the two setup commands from [Commands](#commands) there once.

---

## Commands

One rule holds in every lab: the terminal runs only the two setup commands below and the two lab commands after them, one command at a time, and you create and edit files in the editor or through the assistant. You run no Git commands in Activities 01 to 04: the folders are local, and nothing is committed or pushed. Only the bonus Activity 05 runs Git, to put your work on GitHub.

Before anything else in each `end` or `live` folder you open, run its two setup commands, one at a time:

```powershell
py -m venv .venv
```

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

The first creates the folder's `.venv`, with the Python that `py` starts (normally the newest installed), and the second installs into it the packages `requirements.txt` pins, the development tools included. Spec Kit's skills call this `.venv`'s Python. Run both once per folder. Without `py`, run `python -m venv .venv` instead. Behind a package mirror, set `PIP_INDEX_URL` to the mirror's URL first.

Then, from the open `end` folder:

```powershell
.venv\Scripts\python -m pytest -q                         # 42 passed in Activities 01 to 03, 53 in Activity 04
.venv\Scripts\python -m fastapi dev src/payments/main.py  # serve the API at http://127.0.0.1:8000
```

CI runs these, with the tests, on every pull request; you don't run them in the labs:

```powershell
.venv\Scripts\python -m ruff check                        # lint
.venv\Scripts\python -m ruff format --check               # format check
.venv\Scripts\python scripts/check_dependencies.py        # every direct dependency is approved
```

`requirements.txt` is the lock: it pins every package, and `pyproject.toml` declares the direct dependencies. The service itself isn't installed; pytest finds it through `pythonpath = ["src"]`. The running service publishes its API docs at `http://127.0.0.1:8000/docs`. On first start it creates `payments.db` and seeds it with synthetic accounts; delete the file to start over. Running the service is optional: the tests are faster evidence, and they're what CI runs.

The Cards service uses the same commands with `src/cards/main.py`.

---

## One Change Request Through the Day

**CR-2048: Daily outbound transfer limit** asks for a per-tier cap on how much money can leave an account in one day, with rejections stored and audited like every other rejection. It comes from the product owner with business rules, an out-of-scope list, and one open question that the requirements stage has to resolve. [Activity 02](../../activities/02-requirements-and-design/README.md#the-change-request) holds its text.

| Activity | Stage | What you produce |
|---|---|---|
| 01 | Orient the assistant | context files corrected against the code, and `notes/01-orientation.md` |
| 02 | Requirements and design | the approved requirements and design for CR-2048 |
| 03 | Tasks and implementation | the approved task list, then code and tests, one task at a time |
| 04 | Own the pull request | a self-review of the change, a pull request description you can explain, and a review of a teammate's pull request |
| 05 (bonus) | Open a real pull request | your change as a pull request in your own GitHub account, with CI running on it |

Between stages you review the artifact and record the approval as a line in that activity's notes before the next stage starts:

```markdown
**Approved:** requirements, as the product owner, after all six checks passed.
```

In a real team different people approve different stages, each in a comment on the change request that cites the commit; in the lab you play each role.

Every activity also writes a worksheet in `notes/`, such as `notes/01-orientation.md`, that ends with a **Governance check** section ([Chapter 06](06-governance-prompts-permissions-models-and-context.md) explains what goes in it).

---

## Each Activity Starts from the Last Solution

Each activity's `begin` folder is the previous activity's `solution`, so every activity starts from the same place whether or not you finished the last one. If you don't finish, move on with the class.

After you finish, compare your files with your track's `solution` folder. Assistant output varies from run to run, so your files won't match line for line; compare what they cover.

---

## Licenses and Sign-In

Licenses come from your organization; the course doesn't provide seats or subscriptions. Everything in the course runs locally, in the one folder you open in your tool.

- **Kiro:** sign in through your organization's identity provider. The Free plan's 50 credits a month are too few for the day.
- **Copilot:** sign in to VS Code with the GitHub account that holds your organization's Copilot seat.

Which account you sign in with decides which data terms, policies, and approved models apply. [Chapter 06](06-governance-prompts-permissions-models-and-context.md) covers that.

---

## Summary

- Two tracks teach one method: Kiro with steering and specs, or Copilot with instruction files and Spec Kit skills; both run Supervised or Manual all day.
- The Payments service (activities) and the Cards service (demos) share one shape: layered code, four ADRs, convention tests, CI, a PR template, and an approved-dependency policy.
- The class files sit in `$HOME\aidlc-class`; you work in each activity's `end` folder for your track, can follow a demo in its `live` folder, and never open a folder above those in your assistant.
- Each `end` or `live` folder is set up once with `py -m venv .venv` and `.venv\Scripts\python -m pip install -r requirements.txt`; after that the terminal runs only `.venv\Scripts\python -m pytest -q` and `.venv\Scripts\python -m fastapi dev src/payments/main.py`. Files are edited in the editor or by the assistant; nothing is committed or pushed until the bonus Activity 05, and the Copilot folders already hold Spec Kit's files.
- CR-2048 moves from requirements to a reviewed change and its pull request description, with an **Approved** line in the notes between stages.
- Each activity starts from the previous activity's solution, so if you don't finish one, you move on with the class.
