<!-- GENERATED FILE: do not edit. Assembled from AGENTS.course.md + standards/AGENTS.base.md
     by standards/utils/assemble.(sh|ps1). Edit those sources and re-run. -->

<!--
  [THIS COURSE] PROFILE: course-specific values for *AI-Driven Development Lifecycle (AIDLC)*,
  the one-day workshop.

  Cross-course conventions live in standards/AGENTS.base.md. This file holds only what is
  specific to this course. The two are combined into the generated AGENTS.md by
  standards/utils/assemble.sh / standards/utils/assemble.ps1. Edit these sources, not AGENTS.md.
-->

# AI-Driven Development Lifecycle (AIDLC): Agent Guide

This guide orients an AI agent (Claude Code, GitHub Copilot, Kiro, Codex, or any assistant) working on
this courseware repository. It documents **how the course is designed, how the parts relate, and the
conventions every change must preserve**. Read it before editing anything. The **course profile**
below is specific to this course; the **shared standards** that follow apply to every course in the
program. Where the two disagree, this course profile wins.

> **Where this course departs from the shared standards** (each is deliberate):
> 1. **Labs run on students' own machines**, Windows-first with PowerShell, in the tool each student
>    already uses: the **Kiro IDE**, or **VS Code with GitHub Copilot and GitHub Spec Kit**. Kiro
>    doesn't support Codespaces, and the course doesn't use Kiro's remote options, so nothing runs in
>    Codespaces or on a remote host. Each lab folder is a Python project the student sets up with the
>    venv module and pip; students have no uv.
> 2. **Every activity has two tool tracks.** An activity folder holds a shared `README.md`, a complete
>    `README-kiro.md` and `README-copilot.md`, and `kiro/` and `copilot/`, each with `begin/`, `end/`,
>    and `solution/` snapshots.
> 3. **Every demo shows both tools, run concurrently** in one interleaved trail (steps labeled
>    **Kiro** or **Copilot**). A demo folder holds `kiro/` and `copilot/`, each with `start/`, `live/`,
>    and `completed/` snapshots; the instructor works in `live/` from the class zip, with no git.
> 4. **Activities are cumulative on one app and one change request, and fully local, except one
>    bonus.** Students take CR-2048 on the Payments service from requirements to a drafted pull
>    request description, then review a teammate's pull request. Each activity runs in its own `end/`
>    folder from the class zip, which starts from the previous activity's `solution/`; Activities
>    01 to 04 use no git or GitHub, and approvals are recorded in the notes. The bonus Activity 05 opens
>    a real pull request in the student's own GitHub account.
> 5. **Test code lives inside the lab apps.** Generating and judging tests is a taught topic.
> 6. **Images are allowed** in docs and slides, but only the course diagrams (see *Diagrams*).
> 7. **Decks are one per module plus `00-Welcome`**, which has no demo.
> 8. **The outline pipeline also builds a pre-course handout**, the optional responsible-AI pre-read,
>    so the coordinator can send it as a PDF before students can open this private repo. Students do
>    no setup before class.
> 9. **No assessments.** The course has no exit tickets and no `assessments/` folder; the shared
>    standards' assessment rules don't apply.

---

## What this repository is

- **Course:** *AI-Driven Development Lifecycle (AIDLC)*, a one-day applied workshop.
- **Duration:** one day: a 60-minute intro and setup block, then four 75-minute module blocks.
- **Audience:** software engineers in a regulated financial-services organization who have GitHub
  Copilot or Kiro, including occasional users. They know the SDLC, Agile, Git, and pull requests.
  The labs are Python and FastAPI, but the course teaches a method, not Python: never stop to teach
  the language or the framework.
- **Goal:** a disciplined, spec-driven way of working with an AI coding assistant in an existing
  codebase: one change request taken through **requirements, design, tasks, and implementation** to a
  reviewed pull request, with a **human approval at each stage**, and the **governance** that applies
  to each step taught with that step.
- **Scope:** a method and the concepts behind it, not a tour of tool features. Participants practice in
  the assistant they already use. No machine-learning model building.
- **Delivery:** instructor-led. Each module is a short deck, a **live demo in both tools** on the Cards
  service (the instructor runs Kiro and Copilot side by side), and a **hands-on activity** in which
  students take the next stage of CR-2048 on the Payments service, in their own tool, in the
  activity's `end` folder. The docs are a reference.
- **Environment:**
  - [`courseware/utils/deploy.sh`](courseware/utils/deploy.sh) deploys a delivery: the **class repo**
    (this courseware, private, in `training4programmers`), with the **class zip** as its release (tag
    `class-files`). No other repo is made. `courseware/utils/release.sh` builds the class zip,
    `aidlc-class.zip`, from committed `main` without the paths `courseware/utils/release-exclude.txt`
    lists (`.claude/`, the root `.github/`, `.gitattributes`, `.gitignore`, `AGENTS.md`,
    `AGENTS.course.md`, `CLAUDE.md`, `standards/`, `courseware/utils/`, `courseware/validations/`,
    `courseware/instructor/`, `courseware/apps/`, the slide and outline `utils/`,
    `courseware/slides/pptx/`, since the decks' PDFs are enough, and the setup guide and Coordinator
    Checklist in `courseware/setup/`, which the instructor and coordinator read on GitHub; the zip
    keeps `setup/check_setup.py`, which students run in class), with its files
    at the zip's root and LF line endings. A new maintainer-only or instructor-only file or folder goes on that list.
    `courseware/utils/build_site.py`, run by `release.sh` as committed on `main`, then lays the zip out
    for students. What the repo keeps in `courseware/` sits at the zip's root, so the class folder
    holds `activities\`, `demos\`, `docs\`, `setup\`, and the rest directly, and every path to it in the
    course reads `$HOME\aidlc-class\activities\…` (the repo's links are written for its own layout,
    and the builder recomputes them). The course's Markdown pages (everything outside the stage and
    `assets/` folders) are replaced by HTML pages that work offline: the builder renders each
    `README.md` to `index.html` and every other page to `<name>.html` in the same folder, points links
    between pages at the HTML, and gives heading ids the way GitHub does, so the Markdown's anchors
    resolve. Code is highlighted at build time (Pygments), wraps, and has a Copy button; every page
    has a menu (Home, Outline (the course's outline page), Docs, Slides, Demos, and Activities), a
    list of its headings, and a search box over the whole course (a
    search index loaded as a script, so it works from `file://`). The builder adds `site/` (CSS,
    script, search index), and an `index.html` for a linked folder that has no README (the docs'
    module folders). No CDN or third-party script. The class folder's `index.html` opens the course. The stage folders keep
    their Markdown, and the class repo on GitHub keeps all of it.
  - **Students do no setup before class.** The client provides the licenses (Kiro through its
    identity provider, or a Copilot seat), and IT installs Git, Python 3.11 or later with its `py`
    command, and the editor or lets students install them in class (the coordinator checklist). Students don't install the Spec Kit CLI: the
    Copilot activity and demo folders already hold what `specify init` writes.
  - **In block 0** the instructor guides all setup live: read access to the class repo, the class
    files (the class zip) in `$HOME\aidlc-class`, the setup check, and Activity 01's `end` folder open
    in each student's tool. Nobody clones the class repo. No course material gives the download
    step, and no deck covers the setup process: deck 00 holds class content only. As the course progresses, students
    open each activity's `end/` folder (and may follow a demo in its `live/` folder) directly from
    there, one folder at a time, never `$HOME\aidlc-class` itself or any folder above a stage folder,
    because the assistant would read the solutions.
  - Licenses are the client's. The course never provides Copilot seats or Kiro subscriptions.
  - **The lab rule:** each `end/` or `live/` folder is set up once with `py -m venv .venv` and
    `.venv\Scripts\python -m pip install -r requirements.txt` (the `.venv` the Spec Kit skills use);
    after that the terminal runs only `.venv\Scripts\python -m pytest -q` and
    `.venv\Scripts\python -m fastapi dev src/<package>/main.py` (the app's path is required: `fastapi
    dev` finds no default file in a `src` layout), one command per block. Files are created, edited,
    and undone in the editor or by the assistant. No demo and no activity except the bonus Activity 05
    uses git or GitHub.

This is a **content repository**. "Correctness" means:
- pedagogical soundness;
- currency about fast-moving products;
- internal consistency and conformance to the conventions below;
- for the code: both base apps pass Ruff and their tests and keep their planted areas latent; each
  activity's `begin/`, `end/`, and `solution/` folders and each demo's `start/`, `live/`, and
  `completed/` folders form one chain from their base app, and every `solution/` and `completed/`
  passes Ruff and the tests; and the change-request tests fail against the untouched base apps.

---

## Repository map

```
/
├── README.md                 # Landing page: the day, outline summary, courseware links, getting started
├── LICENSE
├── images/                   # The README's two logos, in the repo so the offline pages show them
├── AGENTS.md                 # GENERATED from AGENTS.course.md + standards/AGENTS.base.md (do not hand-edit)
├── AGENTS.course.md          # ⭐ SOURCE: this course profile
├── CLAUDE.md                 # Shim: imports @AGENTS.md
├── standards/                # Shared cross-course standards (submodule-ready; don't edit for this course)
├── .github/
│   ├── copilot-instructions.md        # Thin pointer to AGENTS.md
│   └── workflows/validations.yml      # Runs the validations harness
└── courseware/
    ├── apps/
    │   ├── starter-app/      # ⭐ Payments service, initial state → Activity 01's begin/ folders (activities)
    │   └── demo-app/         # ⭐ Cards service, initial state → Demo 01's start/ folders (demos)
    ├── instructor/TEACHING-GUIDE.md   # The day plan, block map, concurrent-demo rhythm, watch-outs
    ├── instructor/DEPLOYMENT-GUIDE.md # deploy.sh, adding students, the stage folders, rehearsal
    ├── setup/                # SETUP-STUDENT-MACHINES.md, COORDINATOR-CHECKLIST.md, check_setup.py
    ├── docs/                 # 4 module folders (module-01..04), one per outline module; README.md is the TOC
    ├── demos/                # 4 demos NN-slug/ (README.md, {kiro,copilot}/{start,live,completed}/, [assets/])
    ├── activities/           # 4 activities NN-slug/ (README.md, README-kiro.md, README-copilot.md, {kiro,copilot}/{begin,end,solution}/, [assets/]), plus the bonus 05-open-a-real-pull-request/ (README.md only)
    ├── slides/               # md/ (5 decks: 00-Welcome + one per module) → pptx/, pdf/ (generated); utils/
    ├── outline/              # md/ (outline + the pre-read) → pdf/ (generated); utils/
    ├── diagrams/             # svg/ (diagram-builder source) → png/ (scale 2), pdf/; README.md index
    ├── utils/                # deploy.sh; release.sh + release-exclude.txt + build_site.py (the class zip, its pages as HTML); sync_stages.py (rebuilds each activity's begin/ and end/ and each demo's start/ and live/); pin_requirements.py (writes requirements.txt into the apps and final stages)
    └── validations/          # pytest harness: apps · integrity · chain · links · generated · style
```

---

## The day layout

[`courseware/instructor/TEACHING-GUIDE.md`](courseware/instructor/TEACHING-GUIDE.md) is authoritative.

| Block | Length | Module | Deck · Demo → Activity |
|---|---|---|---|
| 0 | 60 min | Welcome and setup | deck 00 |
| 1 | 75 min | 1. From SDLC to AIDLC: Assistants, Agents, and Context | deck 01 · demo 01 → activity 01 |
| 2 | 75 min | 2. Spec-Driven Development: Requirements and Design | deck 02 · demo 02 → activity 02 |
| 3 | 75 min | 3. Implementation and Testing from a Spec | deck 03 · demo 03 → activity 03 |
| 4 | 75 min | 4. Owning the Pull Request | deck 04 · demo 04 → activity 04 |

The bonus Activity 05 has no block and no demo. A 75-minute block is about 12 minutes of deck, 20 of demo, 35 of activity, and 8 of debrief. Block 1's deck runs longer (Module 1 has the most concepts) and its activity shorter; block 4
ends with the course wrap-up. **Activities are sized to their block:** 30–35 minutes of work in 3–4
tasks, each task heading carrying a minute budget. Each activity starts from the previous activity's
`solution/`, so a student who doesn't finish moves on with the class; no README names a stop point.

Module *N* ↔ outline Module *N* ↔ `docs/module-0N-*` ↔ deck `0N` ↔ demo and activity `0N`.

---

## Pedagogical spine

### Progression

One change request moves through the whole day: **orient the assistant (context) → requirements →
design → tasks → implementation with tests → own the pull request**, with an approval gate between
stages and the governance considerations of each stage taught with it. Every module ends with an
activity on the Payments service that starts where the previous activity's solution ends.

**No repetition.** Each pair teaches the next stage; a later pair reuses an earlier technique only as a
step (for example, verifying a claim against the code is Activity 01's exercise and only a step later).

### The two tracks and the stage mapping

Both tracks teach the same method. Docs, decks, and demos name both tools at every stage; each track
README speaks only to its tool.

| Stage | Kiro | GitHub Copilot + Spec Kit |
|---|---|---|
| Context (01) | steering: `.kiro/steering/product.md`, `tech.md`, `structure.md` (Generate Steering Docs), plus `standards.md` pointing at the ADRs with `#[[file:…]]` | `.github/copilot-instructions.md` (drafted by an Agent prompt that names the file), plus `.specify/memory/constitution.md` from `/speckit-constitution` |
| Requirements (02) | a Feature spec, Requirements-First, named `daily-transfer-limit` → `.kiro/specs/daily-transfer-limit/requirements.md` (EARS) | `/speckit-specify` with `SPECIFY_FEATURE_DIRECTORY=specs/001-daily-transfer-limit` → `spec.md`, `checklists/requirements.md`; `/speckit-clarify` |
| Design (02) | `design.md` | `/speckit-plan` → `plan.md`, `data-model.md` (plus `research.md`, `contracts/`, `quickstart.md`) |
| Tasks (03) | `tasks.md` (traces `_Requirements: x.y_`) | `/speckit-tasks` → `tasks.md`; `/speckit-analyze` |
| Implement (03) | run one task at a time (**Start task**), not **Run All Tasks** | `/speckit-implement` scoped to one task at a time (`/speckit-converge` is taught in the docs, not used in a lab) |
| Approval gate | review and edit the artifact, then record the approval in the notes before the next stage starts (in a team: a comment on the CR issue citing the commit) | same |
| Permission mode | **Supervised** (where the chat shows an Autopilot switch instead: off) | **Manual permissions** (the default), in the Copilot harness |

Rules for both tracks:
- In a team, the approval record is a **comment on the CR issue citing the artifact's commit SHA**,
  posted by the approver; the docs and decks teach it. In the lab it's a line in the notes worksheet,
  `**Approved:** <artifact>, as the <role>, after all <n> checks passed.`, written before the next
  stage starts. The docs explain segregation of duties (the product owner approves requirements, an
  architect or lead approves design); in the lab the student plays each role.
- Prompts cap the output (at most 6 requirements, a one-page design, at most 5 tasks with tests inside
  each task) so the review fits the block.
- Kiro's **Quick Spec** (no approval gates) and **Run All Tasks** are taught as the counter-examples to
  the gated method, never used in a lab.
- Spec Kit on the brownfield repo: `specify init --here --force --integration copilot --script py
  --non-interactive` (skills in `.github/skills/speckit-<command>/SKILL.md`, invoked as
  `/speckit-<command>`). It adds `.github/skills/` and `.specify/` and touches nothing else (verified
  with 1.4.0). Students never run it: Activity 01's Copilot `begin/` and Demo 01's Copilot `start/`
  already hold its 1.4.0 output, made with `specify init …` (specify-cli 1.4.0) in a copy of the app
  whose `.venv` already existed. Its Python scripts in `.specify/scripts/python/` fail the apps' Ruff rules,
  so both apps set `extend-exclude = [".specify"]` under `[tool.ruff]` and CI's lint steps pass on a
  Copilot-track repo. The skills call `.venv/Scripts/python.exe` in the open folder, which the
  folder's two setup commands create. Spec Kit no longer creates a branch per feature.
  `.specify/feature.json` (the active feature) is git-ignored by Spec Kit, so the stage folders drop
  that line from `.specify/.gitignore` and the pointer reaches the zip.
- Never teach VS Code prompt files or the Local harness (deprecated).

### The two lab apps

| | **Payments service** (activities) | **Cards service** (demos) |
|---|---|---|
| Package | `payments` (`src/payments/`) | `cards` (`src/cards/`) |
| Source → copies | `courseware/apps/starter-app/` → Activity 01's `begin/` folders | `courseware/apps/demo-app/` → Demo 01's `start/` folders |
| Where it runs | each activity's `kiro/end/` and `copilot/end/` folders, from the class zip | each demo's `kiro/live/` and `copilot/live/` folders, from the class zip |
| Change request | **CR-2048 Daily outbound transfer limit** | **CR-311 Freeze and unfreeze a card** |

**Shape (both apps):** Python 3.11 or later (`requires-python = ">=3.11"`, Ruff's `target-version =
"py311"`), FastAPI, Pydantic v2, pydantic-settings, SQLAlchemy 2.1 (sync) on SQLite, pytest, Ruff.
pip installs every package from a committed `requirements.txt`, the lock: every package pinned, the
development tools included (`pyproject.toml` declares them in `[dependency-groups] dev`), no hashes.
There's no build backend and nothing installs the service: pytest finds it through
`pythonpath = ["src"]`, and `fastapi dev` loads it from its path. Layers `api/` → `services/` (rules
as small functions, one service owns the transaction) → `repositories/` → `models.py`; `domain/`
(money formatting, errors); `config.py` (tier policy); `clock.py` (the injected clock); `audit.py`;
`seed.py` (synthetic data). `docs/ARCHITECTURE.md` and `docs/adr/0001..0004` (integer minor-unit
money, problem+json errors, audit every state change, injected UTC clock) are the standards a design
must conform to. `tests/test_conventions.py` checks the ADRs that can be checked mechanically. Each
app has `.github/workflows/ci.yml` (Python 3.11 from `actions/setup-python`, the pip install, Ruff,
format, pytest, approved dependencies),
`.github/pull_request_template.md` (CR link, spec links, AI-assistance disclosure, review checklist),
`dependency-policy.toml` with `scripts/check_dependencies.py` (every direct dependency must be approved
there), `README.md` (each command in its own `powershell` block, for copy and paste; the integrity
gate checks every app and stage README), and `CHANGELOG.md`.

**Keep the themes separate:** no Payments code or wording in a demo, no Cards code in an activity.

**The apps look like real projects.**
- No course scaffolding inside them: no `TODO`s, no hints, no mention of activities or of the change
  requests, because the assistant reads all of it as context.
- **No AI customization files in the base apps:** no `.github/copilot-instructions.md`, `AGENTS.md`,
  `.kiro/`, `.specify/`, or `.github/skills|agents|prompts|instructions/`. Pair 01 adds them.
- **Synthetic data only.** No real names, account numbers, IBANs, or card numbers. Cards stores a vault
  token and the last four digits. No number anywhere may be Luhn-valid as a card number or pass an
  IBAN checksum (corporate DLP can block such files).

**Planted areas, kept latent.** Never reveal a plant in docs, slides, code comments, or the apps' own
docs, and never fix one before its pair:

| Plant | Payments | Cards | Found or used in |
|---|---|---|---|
| A stale statement in `docs/ARCHITECTURE.md` | step 2 says idempotency keys are unique service-wide (they're per debtor since 1.3.0) | step 4 says declined authorizations are discarded (stored since 2.0.0) | pair 01, which fixes it |
| An easy-to-misstate behavior | a replay returns **200** with the original body and `Idempotent-Replayed: true` | a decline is **200** with `approved: false` | pair 01's verification |
| The injected clock a design must use | `clock.Clock`; `datetime.now()` in a design is a finding | same | pair 02 design review |
| The change request is unimplemented | `tests/test_daily_limit.py` fails on the base app | `tests/test_card_freeze.py` fails on the base app | validations |

**CR-2048 settled answers** (both tracks must reach the same code): the limit lives in `TierPolicy`
(`daily_outbound_limit_minor`: standard 500000, premium 2500000, business 10000000); "outbound" means
payments the account sends; one currency per account; the day is the **UTC calendar day** (the
clarification answer, given by the product owner in a collapsed block); only completed payments count;
a payment that reaches the limit exactly is allowed; an over-limit payment is stored as `rejected`
with `daily_outbound_limit_exceeded`, returned as the existing 422 problem whose detail states what
remains today, and audited; the idempotency lookup runs before the limit, so a replay still returns
the original result; the daily-limit rule runs after the per-payment maximum and before the funds
check; concurrent submissions are out of scope (an expected AI-review finding on the teammate's pull request in pair 04).

**CR-311 settled answers:** reasons `suspected_fraud`, `misplaced`, `customer_request`; a frozen card
declines with `card_frozen` (rule after `card_closed`); freezing a closed card is 409 `card_closed`,
freezing a frozen card 409 `card_already_frozen`, unfreezing a card that isn't frozen 409
`card_not_frozen`; a frozen card can be closed; `card.frozen` and `card.unfrozen` are audited with the
reason. Who may unfreeze a card frozen for suspected fraud is the clarification point; the product
owner's answer: any caller for now, fraud-only unfreeze is a later change (CR-318).

### Demos and activities (4 pairs)

- **Numbering and slugs:** `01-orient-the-assistant`, `02-requirements-and-design`,
  `03-tasks-and-implementation`, `04-own-the-pull-request`, identical in `demos/` and `activities/`.
  A demo and its activity teach the **same stage** on **different change requests**.
- **Kinds** (shown in `activities/README.md`): **Explore** (01), **Build** (02, 03), **Review** (04), **Bonus** (05).
- **One body of work, in stage folders.** Students work in each activity's `kiro/end/` or
  `copilot/end/` folder; the instructor works in each demo's `kiro/live/` and `copilot/live/` folders.
  Each pair continues where the last left it.
  - **An activity folder** holds `README.md`, `README-kiro.md`, `README-copilot.md`, and, per track,
    three whole copies of the Payments app: `begin/` (where the activity starts), `end/`
    (byte-identical to `begin/`; the student works here), and `solution/` (**one good answer**, the
    authored end state). Activity 01's `begin/` is `courseware/apps/starter-app/`, plus, in
    `copilot/`, the scaffolding `specify init` 1.4.0 writes with `--script py`; every later `begin/` is
    the previous activity's `solution/`.
  - **A demo folder** holds `README.md` and, per track, three whole copies of the Cards app:
    `start/` (where the demo begins), `live/` (byte-identical to `start/`; the instructor works here),
    and `completed/` (the authored end state, also the fallback). Demo 01's `start/` is
    `courseware/apps/demo-app/`, plus, in `copilot/`, the same Spec Kit scaffolding; every later
    `start/` is the previous demo's `completed/`.
  - Edit only `solution/` and `completed/` (or the base apps), then rebuild the other stages with
    `courseware/utils/sync_stages.py`. The stage folders hold no local state (`.venv`, caches,
    `*.db`); Copilot stage folders keep `.specify/feature.json` from pair 02's final stage on.
  - In both, Kiro specs include `.config.kiro`, and **app code, tests, and app docs are byte-identical
    across the two tracks**; only the context files, spec artifacts, and `notes/` differ.
  - **Python and pip, no uv.** Each `end/` or `live/` folder gets its `.venv` from `py -m venv .venv`
    (`python -m venv .venv` without `py`) and its packages from
    `.venv\Scripts\python -m pip install -r requirements.txt`, once per folder; Module 1's *Your Lab
    Environment* chapter gives both, and each track README's Task 1 runs them. The oldest Python is
    `MIN_PYTHON` (3.11; the code needs `datetime.UTC` and `tomllib`, Spec Kit's scripts 3.11) in both
    `courseware/validations/support.py` and `check_setup.py`, kept equal by the chain gate.
    `requirements.txt` is the same in every copy of an app; maintainers regenerate it with
    `courseware/utils/pin_requirements.py`. Maintainers keep uv for their own tools (the validations,
    `sync_stages.py`, `pin_requirements.py`, the release build); the style gate fails on a uv command
    or file named anywhere in `courseware/` outside the `utils/` folders, `validations/`, the
    Deployment Guide, and Spec Kit's `.specify/` scripts.
  - `assets/` (optional): files a pair needs that no earlier pair creates (the change request text, the
    demo 04 prompt-injection sample). The README shows each verbatim as a fenced block to paste.
- **Pair inputs (Activity 04).** Activity 04's stage folders each hold `review/`, a teammate's sample
  pull request for CR-2048: `PR-description.md` (track-specific spec links) and `cr-2048.diff` (their
  diff against the service as it was before CR-2048, identical across tracks). Both are authored in
  `solution/` and copied into `begin/` by `sync_stages.py` (`PAIR_INPUTS` in the validations'
  `support.py`), and `end/` copies `begin/`. The pull request has deliberate problems; only
  `solution/notes/04-pr-review.md` reveals them, and no doc, deck, guide, ticket, or index names or
  hints at one. The docs may teach the kinds of failure they belong to (an unapproved dependency, a
  weakened convention test, a rule that reads the system clock) as long as no passage mentions the
  teammate's pull request.
- **The bonus Activity 05** (`05-open-a-real-pull-request/`) is one `README.md` for both tools, with no
  stage folders and no demo, about 20 minutes, done in class by a student who finishes
  Activity 04 early or after class. It works in the student's Activity 04 `end/` folder: a private
  repository `aidlc-payments` in the student's own GitHub account (or an empty repository the
  coordinator provides), the pre-CR-2048 service committed as `main`, the change pushed on
  `cr-2048-daily-limit`, and a pull request opened with the description from
  `notes/04-pr-description.md`, with its changed files and CI run read. On the Copilot track the student
  also requests a Copilot code review where the seat and the organization's policy allow it. It is the only activity that uses git
  or GitHub.
- **No catching up.** Each activity starts from the previous `solution/`, so track READMEs have no
  *If you're behind* block and no stop point.
- **Worksheets.** Each activity writes `notes/NN-<slug>.md` (Activity 04 writes four:
  `04-self-review.md`, `04-pr-description.md`, `04-pr-review.md`, `04-personal-plan.md`); every notes
  file except `04-pr-description.md`, which follows the pull request template, ends with a
  **Governance check** section, and approvals are recorded there.
  `<track>/solution/notes/` holds a realistic filled-in example.
- **Change-request tests** live in dedicated files (`tests/test_daily_limit.py` in Activity 03's
  `kiro/solution/`, `tests/test_card_freeze.py` in Demo 03's `kiro/completed/`); the validations prove each fails
  against its base app by failing tests (not by a collection error).
- READMEs judge outcomes (**Expected:**), never exact AI output. Test counts are reference counts.
- Activities have no Stretch goals.

### Currency

This course is about products that ship weekly, so **currency is the biggest accuracy risk. Verify
every product claim against kiro.dev/docs and kiro.dev/changelog, github.github.io/spec-kit and
github.com/github/spec-kit/releases, docs.github.com/copilot, github.blog/changelog,
code.visualstudio.com/docs, and docs.python.org and pip.pypa.io before asserting it.** Prefer describing behavior over quoting button
labels. As of the last verification (2026-12-05):

- **Kiro** (IDE 1.6.42, CLI 3.8.1; the course was checked on IDE 1.4.178):
  - Surfaces: IDE (on a VS Code foundation; extensions from Open VSX), CLI, Web; Windows 10/11 x64 and
    ARM64. **Kiro for VS Code** (since 2026-11-19, every plan, VS Code 1.145+, local workspaces only)
    is an extension whose labels can differ from the IDE's; the Kiro track and the setup check use the
    IDE. Since IDE 1.5.11 the IDE can work on a Linux host over Remote SSH or in a Dev Container (not
    used in the course); Kiro doesn't support Codespaces.
  - Sign-in: GitHub, Google, AWS Builder ID, IAM Identity Center, external IdPs (Okta, Entra ID).
    Enterprise accounts are opted out of content use for service improvement; Free and individual
    plans may have content used unless the user clears **Content Collection for Service Improvement**
    (Settings → Telemetry and Content). Free-tier inputs may be kept up to 60 days for abuse detection.
  - **Memory** (since 1.4.0) carries what Kiro learns into later sessions; a per-user setting, set
    from the **Memories** view, with three levels since 1.5.11 (**Use and create new memories**, **Use
    but don't create**, **Don't use**), default **Don't use** (**Off** before 1.4.215). **Memory sync**
    across an account's devices (IDE 1.6.2) needs its own consent and is off by default; on Enterprise
    Management profiles an admin must first allow it (`cloud_memory.enabled`, default false). Labs keep
    both off.
  - Plans and credits: Free 50 credits per month (too few for the day); individual Pro, Pro+, Pro Max,
    Power; team and enterprise subscriptions with pooled credits (no plan is named "Teams"). Credit
    multipliers per model; **Auto** routes between models. Admins can turn on an approved-model list
    (only the selected models, Auto among them if selected, are then available, and new models wait
    until selected), set a default model applied to every client, and control MCP. Kiro's docs no
    longer say whether Auto stays within the list, so an organization that wants processing on named
    models approves only those and leaves Auto unselected. **Enterprise Management** (GA) applies one
    policy to the IDE, CLI, and Web: command rules, the default model, prompt logging, a required
    sandbox, credit limits, and steering, skills, and Powers distributed to every user.
  - Specs: Feature specs (**Requirements-First** or **Design-First**; 1.4.178 labels them **Build a
    Feature** and **Requirements** / **Technical Design**), Bugfix specs (`bugfix.md`), and **Quick
    Spec** (all three files without approval gates); optional **Analyze Requirements** before the
    design. Kiro's docs start a spec from **+** under **Specs** or from **Spec** in the chat pane,
    then Feature or Bugfix, then the workflow; in IDE 1.6.42, **+** under **Specs** opened a one-line
    idea box with no Feature or workflow choice and flattened a multi-line prompt, while **Spec** in
    the chat kept the prompt intact and wrote requirements first, so the labs start specs from the
    chat. **Plan mode** is a read-only planning agent whose plan stays in the chat. Files in
    `.kiro/specs/<name>/`: `requirements.md` (EARS: WHEN … THE SYSTEM SHALL …), `design.md`, `tasks.md`,
    plus `.config.kiro` (written by the IDE, undocumented). Review passages with Markdown Review
    comments; tasks run one at a time (**Start task**) or all (**Run All Tasks**, **Run All** on the
    toolbar, in parallel waves, required tasks only). Generated test sub-tasks are often optional
    (trailing `*`), so the prompts make them required.
  - Steering: `.kiro/steering/*.md` (default `product.md`, `tech.md`, `structure.md`, generated in
    the **Agent Steering & Skills** section, **Steering** in older builds: Kiro's docs name a
    **Generate Steering Docs** button or **+** > **Foundation steering files**; IDE 1.6.42 showed no
    Generate button, and its **+** menu item was **Project steering files**),
    inclusion modes `always` (default), `fileMatch` with `fileMatchPattern`, `manual`, `auto`;
    `#[[file:path]]` includes a file. `AGENTS.md` is also read.
  - Chat context: `#Git Diff`, `#Problems`, `#Terminal`, files and folders.
  - Permission modes: **Supervised** (pauses after each turn that edits files, for accept or reject per
    hunk, and asks before actions whatever the allow rules say), **Accept file changes** (formerly
    Autopilot; edits without asking, asks before commands, and runs what an allow rule permits),
    **Approve for me** (a model approves what no rule settles); command rules in `permissions.yaml`
    (deny > ask > allow),
    kept outside the repo in `~/.kiro/settings/` and `~/.kiro/workspace-roots/<hash>/`. Where
    **Approve for me** isn't available, the chat shows an Autopilot switch instead (off is
    **Supervised**, on is **Accept file changes**). The **Agent Autonomy** setting sets the starting
    mode for new chats and still names its values Autopilot and Supervised (Autopilot on a fresh IDE
    1.6.42 install). Checkpoints: Restore and Revert; shell and MCP changes aren't tracked. In IDE
    1.6.42, steering generation and **Start task** sub-agents proposed PowerShell commands that write
    files (`Set-Content`, `[IO.File]::WriteAllText`), skipping Supervised review and checkpoints;
    **Deny** plus a request for the file-editing tools fixed it, and a steering rule to change files
    only with the file-editing tools kept later tasks on them. Optional command sandbox (off by
    default; an organization can require it).
  - **Code References: Reference Tracker** (off by default; admins can turn it off for all users).
  - Hooks `.kiro/hooks/*.json` (`*.kiro.hook` in older builds); MCP `.kiro/settings/mcp.json`; Powers;
    GitHub app `/kiro` on issues and PRs. **Kiro reviewer** (preview since IDE 1.6.8, 2026-12-01;
    paid plans; off until `kiroAgent.codeReview.enabled` is turned on; modes **Only when asked**, **All
    pull requests**, **Fix until clean**; one fixed model during the preview; admins can't turn it off
    for an organization during the preview) reviews changes before a pull request, and a GitHub Action
    (`kirodotdev/kiro-reviewer-action`) can review pull requests. The labs don't use it.
- **GitHub Spec Kit** (latest 1.4.8, 2026-12-04; the course pins **1.4.0**, 2026-11-10; recheck that
  `specify init` touches nothing else before moving off 1.4.0, since the current Copilot guide
  documents hooks in `.github/hooks/`):
  - Install: `specify-cli` on PyPI (since 0.9.4), Python 3.11+; Spec Kit's docs install it with
    `uv tool install`, the course's docs with `py -m pip install specify-cli==1.4.0`.
  - `specify init --integration copilot` (`--ai` was removed in 0.10.0); `--script sh|ps|py`;
    `--here --force` for an existing repo; `--non-interactive`;
    `--integration-options="--no-model-invocation"` limits the skills to explicit `/` use (taught as an
    option, not used in the labs).
  - Copilot integration installs **skills** (default since 0.16.0) in `.github/skills/speckit-<cmd>/`,
    invoked `/speckit-constitution`, `-specify`, `-clarify`, `-plan`, `-checklist`, `-tasks`,
    `-analyze`, `-implement`, `-converge`. Older docs and blogs (and parts of Spec Kit's own command
    reference) use `/speckit.specify`; teach the hyphen. `taskstoissues` left core in 1.3.0 and lives
    on in the opt-in `github` extension. An enterprise that restricts skills to plugins may stop
    Copilot loading these repository skills (see the Copilot bullet).
  - With `--script py` the skills call the interpreter `specify init` resolved: the project's
    `.venv/Scripts/python.exe` when `.venv` exists (so the stage folders were made after the `.venv`
    was, and the setup commands in an `end/` or `live/` folder create the `.venv` they call),
    else `python3`, `python`, or Spec Kit's own interpreter. No `python` on PATH is needed.
  - `/speckit-specify` presents up to three open questions itself (a table of options) when
    `[NEEDS CLARIFICATION]` markers remain; `/speckit-clarify` takes an option letter or an answer of
    five words or fewer. `/speckit-constitution` leaves a Sync Impact Report comment to delete.
  - Feature folders `specs/NNN-name/` (sequential by default); the active feature is in
    `.specify/feature.json` (git-ignored); branches only with the optional git extension.
- **GitHub Copilot in VS Code** (VS Code 1.149, 2026-12-02): harness chosen in the **Session Target**
  picker; the Copilot harness is the default (Local is deprecated, removed by February 2027, and is the
  only harness that runs prompt files). Built-in agents **Ask**, **Agent**, **Plan** (`/plan`; the
  **Review Plan** card offers **Implement Plan**, **Approve Plan Only**, **Implement with Autopilot**,
  **Reject**). Permission levels: **Manual permissions** (default), **Assisted permissions**,
  **Allow all**; **Autopilot** is a separate mode in the Copilot harness that keeps the agent working
  across turns while the permission level still decides which actions wait for approval (only in
  Local is it a permission level that approves tool calls). In the Copilot harness a response shows
  no references list; it opens with a collapsed **Completed *n* steps** line that lists the files
  read and the searches run. **Restore Checkpoint** undoes edits, not terminal commands. **Sandboxing for terminal** is
  optional (experimental on Windows). **Copilot Memory** (Copilot harness; the same store serves
  Copilot CLI, the cloud agent, and code review) keeps repository facts and user preferences on
  GitHub and recalls them when a session starts. The personal setting on GitHub.com (**Copilot
  settings > Features > Copilot Memory**) offers **User memories allowed**, **Repository memories
  allowed**, **User and repository memories allowed**, and **Don't use memories**. VS Code's docs
  list `chat.copilot.memory.enabled` ("Use Copilot Memory in local Copilot sessions", default on);
  GitHub's docs say that setting is off by default and applies to Local Agent Host sessions; and
  VS Code 1.149.0's Settings didn't show it for the Copilot harness, only
  `chat.copilot.memory.local.enabled` and `chat.copilot.memory.mode` (checked 2026-12-05). On Business
  and Enterprise, user preferences stay off until an owner enables the policy, and repository facts
  are allowed unless an enterprise, organization, or repository setting restricts them. Labs keep it
  off with the personal setting **Don't use memories**, and turn off any memory setting VS Code's
  Settings shows for `copilot memory`. Experimental
  repository-local memory (`chat.copilot.memory.local.enabled`, off by default) writes
  `.github/copilot-memories.jsonl` into the working tree; labs keep it off. **Auto** picks one enabled
  model per request; **Copilot Fusion** (GA 2026-10-28) can orchestrate several models for one task,
  has effort levels **Standard**, **High**, and **Max**, bills each model it uses at that model's
  rate, and picks only from models the organization's policies enable. VS Code's picker lists both;
  GitHub's docs say other surfaces can show Fusion in place of Auto. Record Fusion and its effort
  level the way you'd record a model. Billing in **AI Credits** (1 credit = $0.01); Business seats include 1,900 and
  Enterprise 3,900 credits per user per month, pooled; usage in **Copilot settings > Usage**. Copilot
  code review (effort levels Lite, Balanced (default), Max, Adaptive; Adaptive in preview; credits
  plus Actions minutes) can be requested on a PR where the seat and repo allow it. **Copilot
  approvals** (GA 2026-10-28, off by default) let a Copilot approval count toward required approvals;
  the course keeps them off. VS Code's docs create an instructions file from **Chat: Open
  Customizations** (**Instructions**, then **+** next to **Workspace**), which offers the harness's
  project file, such as `AGENTS.md`; the labs use an Agent prompt that names
  `.github/copilot-instructions.md`. **Team plugin defaults** (GA 2026-11-18, Business and
  Enterprise) enable the plugins a team's maintainer picks, with their skills, agents, hooks, or MCP
  servers, for every member. Content
  exclusion is Business/Enterprise only, covers agents too, and isn't a security boundary. Since
  2026-11-16 an enterprise admin can require customizations to come from plugins or managed settings
  (`strictPluginOnlyCustomization`), per category: skills, custom agents, hooks, MCP servers, and
  extensions. With skills restricted, Copilot likely won't load the `/speckit-*` skills in
  `.github/skills/` (not yet checked hands-on), so the client confirms it's off for skills. Teach
  models by tier and family, and name specific models only in dated tables.
- **GitHub rulesets** on private repositories need GitHub Pro (personal) or Team/Enterprise (org);
  the Module 4 docs say so.
- **Python on Windows and pip** (checked 2026-12-08): python.org's **Python install manager** (from python.org or the
  Microsoft Store; commands `python`, `py`, and `pymanager`) replaces the full installer, deprecated
  since 3.14 and not produced for 3.16 or later, and the old `py` launcher; `py` with no version starts
  the default runtime, the newest stable release unless configured. pip 24.2 and later trusts the
  system certificate store as well as its own bundle (Python 3.10+); a `.venv` made with Python 3.11
  starts with pip 24.0 (3.11.15), one made with 3.12.13 with pip 25.0.1. `PIP_INDEX_URL` sets a
  mirror, `PIP_CERT` a certificate bundle.
- **AWS AI-DLC** (the term's origin): the AWS method (Inception, Construction, Operations; "mob
  elaboration"; bolts) and the open-source `awslabs/aidlc-workflows` (v2.11.5, now five phases). Docs
  name it as background and contrast it with this course's four gated stages; no lab uses it.
- **Lab stack** (frozen for delivery on 2026-12-05: every pin and every locked package was released on
  or before 2026-11-28, at least a week before): Python 3.11 or later (the validations run every final
  stage on 3.11 and 3.15), `fastapi[standard]` 0.165.0, `pydantic` 2.14.4, `pydantic-settings` 2.16.3,
  `sqlalchemy` 2.1.9, `pytest` 9.2.0, `ruff` 0.17.6. Each app's `requirements.txt` pins what uv
  resolves for `requires-python` with `--exclude-newer 2026-11-29T00:00:00Z`
  (`courseware/validations/pinning.py`, written by `courseware/utils/pin_requirements.py`; the apps
  gate fails when it's stale), and every pin installs from a wheel on 3.11 and on 3.15.2. Actions
  pinned to full versions: `actions/checkout@v7.0.1` and `actions/setup-python@v7.1.0` with
  `python-version: "3.11"`, the oldest Python the apps declare. A version bump changes the
  `pyproject.toml` of both apps and of every `solution/` and `completed/` folder, then
  `pin_requirements.py`, then `sync_stages.py`, then the `pyproject.toml` and `requirements.txt`
  sections of Activity 04's `review/cr-2048.diff` (regenerated against the bumped service),
  re-verified with the harness. Never add Hypothesis or any other dependency to an
  app or a stage folder; write property-style cases with
  `pytest.mark.parametrize`.

---

## Course-specific conventions

- **Themes:** activities use **Payments** (accounts, payments, ledger, tiers); demos use **Cards**
  (cards, authorizations, freezes). Concept diagrams are domain-neutral.
- **Docs:**
  - Four module folders, `docs/module-0N-<slug>/`, one per outline module, each holding `NN-slug.md`
    chapters (about one per outline bullet, plus *Your Lab Environment* in Module 1).
  - `docs/README.md` is the single index.
  - Each chapter covers both tools where the topic is tool-specific (a short **Kiro** and **Copilot +
    Spec Kit** subsection or a two-column table), and keeps each example to one app's domain.
  - **Code ⇒ docs ⇒ slides:** every technique a demo or activity teaches has a doc chapter, and every
    demo's technique is in its deck.
- **Activities:**
  - `README.md` (shared): `# Activity NN: <Title>`, then Objective, Prerequisites, Skills Practiced,
    any shared inputs (the change request, a checklist), **Choose your track** (a table linking both
    READMEs and both `solution/` folders), Requirements, Reference, Glossary.
  - `README-kiro.md` / `README-copilot.md`: `# Activity NN: <Title> (Kiro)` /
    `(GitHub Copilot + Spec Kit)`, then **Instructions** (the fixed opening paragraph, a `**Time:**`
    line with the total, then `### Task N: <title> (NN min)` with **Expected:** outcomes and any
    collapsed hints), the line "When you're done, email your instructor.", then **Reference** and
    **Glossary**. Task
    1's first step opens `$HOME\aidlc-class\activities\NN-slug\<track>\end` with **File >
    Open Folder**, trusts it, runs the two setup commands, then `.venv\Scripts\python -m pytest -q`
    (42 passed in Activities 01 to 03, 53 in 04), each command in its own block.
  - The fixed opening paragraph (tool name varies): "Do this work in this activity's `kiro\end`
    folder, open in Kiro. It starts where Activity NN's solution ends: <what it holds>. `kiro/solution/`
    shows one good answer: the same folder at the end of this activity. Kiro's output varies, so
    compare what it covers, not how it's written." Activity 01's second sentence says what the
    Payments service holds before any context file.
  - 900–1,400 words of prose for `README.md` plus one track README together (code blocks excluded),
    and 3–4 tasks.
  - **Students write every prompt that does the work.** The step gives the parts, then a sample in a
    collapsed `<details><summary>Possible prompt</summary>` block, as a fenced `text` block indented 3
    spaces under the numbered step. Outside a Possible prompt block, a `text` block in a track README
    is a one-line fixed input: a bare command (`/speckit-clarify`, `/speckit-analyze`). The CR-2048
    text and the product owner's short answer are fenced blocks in Activity 02's `README.md`.
  - The same command rules as the demos: no git, copy, or other file-system commands; the only terminal
    commands are the folder's two setup commands, `.venv\Scripts\python -m pytest -q`, and
    `.venv\Scripts\python -m fastapi dev`, one per `powershell` block. A broken rule in Activity 03 is
    undone in the editor. The bonus Activity 05 is the exception: its terminal blocks hold `git`
    commands or `.venv\Scripts\python -m pytest -q`.
  - No optional or conditional steps. Where a tool's behavior varies, the step's **Expected:** says what
    to keep, undo, or steer.
  - Don't print a value before the step that asks the student to work it out. No example reveals a
    plant before its pair.
- **Demos:**
  - `README.md`: `# Demo NN: <Title> (Cards)`, then Concept → Demo trail → Compare the two → If Kiro
    does something different → If Copilot does something different → How it relates to the activity →
    Reference → Glossary. No separate Setup section.
  - The trail opens with one line on what Kiro (`kiro/live`) and VS Code (`copilot/live`) have open,
    then numbered steps with no time budgets. A step that prompts names the tool (**Kiro** or
    **Copilot**), the mode, and the model tier, gives the exact prompt as a fenced `text` block inside
    the step, then a blank line and **Good:** bullets (the expected result). Steps have no Red flags
    list. While one tool generates, the next step works in the other.
  - **Every prompt is pre-written** and every piece of code or file content is a fenced block, so it
    can be copied from GitHub.com. Where a tool's behavior varies, the step still sends its next
    prompt (an answer, an approval). A known tool deviation that needs a recovery (a shell command to
    deny, a terminal command to skip, a follow-up question) goes under *If Kiro does something
    different* or *If Copilot does something different*, with its own pre-written prompt.
  - **No optional or conditional steps**, and no git, copy, or other file-system commands: the only
    terminal commands are the folder's two setup commands (`py -m venv .venv`, then
    `.venv\Scripts\python -m pip install -r requirements.txt`), `.venv\Scripts\python -m pytest -q`,
    and `.venv\Scripts\python -m fastapi dev`, one command per `powershell` block, and the tests run
    only where their result is the point. Files are created, edited, and
    deleted in the editor or by the assistant.
  - **No GitHub steps.** Demos have no issue, commit, approval comment, or pull request; the approval
    gate is the prompt that approves a stage and starts the next. The activities record each approval
    in the notes; the decks and docs teach the GitHub record as team practice.
  - The fallback for a step that goes wrong is the same file in `completed/`, pasted into `live/` in
    the editor. The trail has no lines to say and no teaching commentary.
- **Prompt and paste blocks aren't hard-wrapped.** In every demo and activity README (and the assets
  they show), a `text` or `markdown` block holds each paragraph, list item, or field on one line, so it
  wraps on screen and pastes into a chat as written. Lines break only where the content does: between
  paragraphs, list items, headings, or fields, and after a `/speckit-specify
  SPECIFY_FEATURE_DIRECTORY=…` line.
- **Acronyms and the glossary.** Every demo and activity README, the two indexes included, writes out
  each acronym at its first use in prose, with the acronym linked to the file's glossary:
  `architecture decision records ([ADRs](#glossary))`. A product name or UI label that contains one
  keeps its wording: `IAM Identity Center ([IAM](#glossary): Identity and Access Management)`. Text
  inside code blocks and inline code is left as written. The file ends with `## Glossary`: one bullet
  per acronym it uses, prose or code, in alphabetical order, as `- **ADR** (architecture decision
  record): <definition>.`, with the same definition in every file except for an example.
- **Title separators are colons:** `# Demo NN: <Title> (Cards)`, `# Activity NN: <Title>`.
- **Outline and pre-read:** `outline/md/AIDLC_Workshop_Outline.md` (the source of record, wording
  from the customer's outline, plus a *Platform (this edition)* line) and
  `AIDLC_Pre-Read_Responsible-AI-Use.md` → `outline/pdf/`. The customer's `.docx` stays local and
  git-ignored in `courseware/outline/`. Edit the Markdown and regenerate; never hand-edit a PDF.
- **Slides:**
  - Decks `slides/md/00-Welcome-Slides.md` and `0N-<Topic>-Slides.md` (N = module).
  - Front matter: `title`, `subtitle: AI-Driven Development Lifecycle`, `author: Module 0N · Demo 0N`
    (deck 00: `author: Welcome and Setup`).
  - Decks 01–04 end with `# Demo & Practice` → `## Demo 0N: …` → `## Your Turn: Activity 0N` →
    `## Summary`.
  - The footer (`COURSE` in `slides/utils/preprocess.mjs`) and the merged PDF name (`COMBINED_NAME` in
    `slides/utils/entrypoint.sh`, `AIDLC-Workshop-All-Slides.pdf`) carry the course name; change them
    together. Delete a deck's PDF when you delete the deck.
  - **No emoji in decks.** After regenerating, run the validations: the **generated** gate fails on a
    clipped slide and on a PDF that no longer matches its deck.
- **Diagrams:** built with the **diagram-builder** MCP tool, named `0N-slug` (N = module); committed as
  `svg/` (source with the embedded model; never hand-edit), `png/` (scale 2, what content embeds), and
  `pdf/`; embedded with `![alt](../../diagrams/png/0N-slug.png)` plus an italic `*Figure: …*` caption in
  docs, and in slides as a `## Title` slide holding only `![w:1000](../../diagrams/png/0N-slug.png)`;
  registered in `diagrams/README.md`.
- **Validations** (`courseware/validations/`, pytest, run with uv on temporary copies so nothing writes
  into `courseware/`; every app and final stage runs in a venv made with only the venv module and
  pip, as students make them): **apps** (Ruff, format, tests, and the dependency check on Python
  3.11; `requirements.txt` matches what `pinning.py` compiles; no `uv.lock`, `.python-version`, or
  build backend, with `requires-python`, Ruff's target, and pytest's `pythonpath` set; Ruff and
  format still passing with Spec Kit's `.specify/` added, no AI customization files, no Luhn- or
  IBAN-valid numbers), **integrity** (folder counts and names, required READMEs, three non-empty stage folders
  per track, assets verbatim in a README, `<track>/<stage>/…` paths a README names exist, terminal
  blocks in demo and activity READMEs hold one command: a setup command,
  `.venv\Scripts\python -m pytest`, or `.venv\Scripts\python -m fastapi dev` (the bonus Activity
  05's hold only `git` commands or `.venv\Scripts\python -m pytest`), the bonus is one README with no
  other files, a multi-line `text` block in a track README sits in a Possible prompt block, index row counts, with five rows in the activities index, the class zip leaves out only maintainer and instructor files, the setup guide and Coordinator Checklist, the base apps, and the decks' PowerPoint copies, and keeps the course content),
  **chain** (each working folder equals its first stage; pair 01 starts from its base app and each
  later pair from the previous final stage plus the pair's inputs (Activity 04's `review/`); every
  `solution/` and `completed/` holds its base app's `requirements.txt` and passes Ruff, the format
  check, the dependency check, and the tests on Python 3.11, and the tests on 3.15; app code
  identical across tracks; the Spec Kit feature pointer kept; `check_setup.py`'s `MIN_PYTHON` equals
  the validations'; the change-request tests fail on the base apps; requirement IDs in tasks
  resolve),
  **links** (relative links and images resolve, and a file in the class zip links only to files in it;
  the class zip built with `build_site.py` has no `courseware/` folder, keeps Markdown only in the
  stage and `assets/` folders, and every link and anchor in its HTML pages and search index
  resolves; every diagram has svg, png, and pdf), **generated** (each deck's PDF has one page per
  slide, holding that slide's words, so a PDF older than its deck or a clipped slide fails; the
  combined PDF is the decks' pages in order; the outline and pre-read PDFs hold their Markdown's
  words; read with `pypdf`, so no PDF tools are needed), **style** (no em dashes; no emoji in
  decks; no uv command or file named in `courseware/` outside the `utils/` folders, `validations/`, the
  Deployment Guide, and Spec Kit's `.specify/` scripts). Run `uv run --project courseware/validations pytest courseware/validations`.
  **Changing an app, a `solution/` or `completed/` file, or a README means re-running the harness
  (after `courseware/utils/pin_requirements.py` for a dependency change and
  `courseware/utils/sync_stages.py` for a stage change) and keeping it green.** `.github/workflows/validations.yml` runs it in CI.
- **Platform voice:** Windows and PowerShell. Each lab folder is set up with `py -m venv .venv` and
  `.venv\Scripts\python -m pip install -r requirements.txt`; lab commands are
  `.venv\Scripts\python -m pytest -q` and `.venv\Scripts\python -m fastapi dev src/<package>/main.py`;
  setup also runs `git --version` and the setup checker (`py check_setup.py`). Everything else
  happens in Kiro, VS Code, the editor, or GitHub.com. macOS and Linux appear only in the setup
  material.
- **Line endings:** `*.sh` and the files executed inside the build containers are LF.
- **Git is installed, not taught.** Students need it on PATH (the tools use it when present) but run
  no git commands, except in the bonus Activity 05, which gives each command. Maintainers work on `main` unless told otherwise. Every commit, here and in the
  deployed repo, is the course author's own, with no co-author trailers.
- **Teaching Guide** (`courseware/instructor/TEACHING-GUIDE.md`): the schedule, block map, the
  concurrent-demo rhythm, preparing the stage folders, and logistics (setup risks, pre-delivery product
  checks, known issues), not teaching advice. Keep it in sync with the pairs and decks.
- **Deployment Guide** (`courseware/instructor/DEPLOYMENT-GUIDE.md`): how a delivery's class repo is
  made with `courseware/utils/deploy.sh` (a single `initial commit`, force-pushed on redeploy, and one
  release, holding the class zip).

---

<!-- ===== Shared cross-course standards (standards/AGENTS.base.md) ===== -->

<!--
  SHARED COURSEWARE STANDARDS: the reusable [PATTERN] base for every course in this
  training program. It is combined with a per-course AGENTS.course.md to produce each
  repo's AGENTS.md (run standards/utils/assemble.sh or standards/utils/assemble.ps1).

  Edit CROSS-COURSE conventions here. Edit COURSE-SPECIFIC values in AGENTS.course.md.
  Never edit the generated AGENTS.md directly.

  This base states conventions that hold ACROSS courses and defers concrete structure
  (folder shapes, numbering scheme, how demos and activities relate, theme(s)) to the
  per-course profile. Courses differ: some group docs into module folders, others number
  them flat; some ship one demo per activity, others a single reference app the activities
  build. Read the course profile above for THIS course's specifics; where the profile and
  this base disagree, the profile wins.

  This folder is intended to become a git submodule shared across courses; see
  standards/README.md for how to promote it.
-->

## How the material is organized (the artifact model)

A course in this program is one body of material seen through a few artifact types. **They are
cross-referenced, not independent**: a change to one usually implies a change to others. Not every
course uses every artifact; the course profile says which exist and where they live.

| Artifact | Typical folder | Audience | Purpose |
|----------|----------------|----------|---------|
| **Docs (topics)** | `courseware/docs/` | Student (reference) | The prose "textbook", one chapter per topic |
| **Slides** | `courseware/slides/md/` | Instructor (projected) | The lecture spine, one deck per outline section |
| **Demos** | `courseware/demos/` | Instructor (performs) | Runnable code shown live: per-activity demos or a single reference app (the profile says which) |
| **Activities** | `courseware/activities/` | Student (does) | Hands-on exercises that apply the docs |
| **Assessments** | `courseware/assessments/` | Both | End-of-module formative checks (one exit ticket per module) |
| **Teaching guide** | `courseware/TEACHING-GUIDE.md` | Instructor | Day-by-day flow and the section→demo→activity map (*only if the course has one*) |

### The relationship graph

- **`docs/README.md` is the docs' table of contents.** It lists every chapter in reading order. When
  you add, remove, or renumber a chapter, update it in the same change. Whether chapters are numbered
  flat or grouped into module folders is set by the course profile. Docs are typically **not** referenced
  by number from anywhere else, so renumbering usually touches only the files themselves and this index.
- **`slides/README.md` and `outline/README.md` are the tables of contents for those folders** (parallel
  to `docs/README.md`). `slides/README.md` maps each deck to its outline section; `outline/README.md`
  lists the outline's sections. They describe folder *content*, distinct from the `slides/utils/` and
  `outline/utils/` READMEs, which document the build pipeline. Adding, removing, or renumbering a slide
  deck or an outline section means updating the matching folder README in the same change.
- **Demos and activities teach the same ideas.** *How* they relate is course-specific: some courses pair
  a self-contained demo one-to-one with each activity (same concept, taught on *different content* per
  the profile's themes); others provide a **single reference app** that the activities build up
  incrementally. Follow the course profile: keep whatever pairing and **theme(s)** it names, and don't
  cross themes the profile says to keep separate.
- **Activities may be cumulative, standalone, or a mix**; the course profile says which. **Where a
  cumulative chain exists, each step continues from the previous step's finished state** (whether that is
  a previous activity's `solution/` folder or the shared reference app). **Preserve that chain when
  editing**: a change to an early step ripples forward. Where the profile uses `begin/`/`end/`/`solution/`
  folders, keep `## Stretch goal` sections **additive** (never reflected in `solution/`) so the next
  step's starting point is unaffected.
- **Assessments are keyed to modules, not days.** The `assessments/` suite is one **formative exit
  ticket per module**, indexed by its own `README.md`. Each ticket's questions are grounded in that
  module's docs, so a change to a module's chapters may mean updating its ticket. The number of tickets
  must match the number of modules the profile defines; keep the per-module framing (never "daily/per-day").
  Assessments are for-the-learner-first and **never graded or ranked**.
- **Index tables must agree.** Every index that lists shared material (the root `README.md` outline,
  `docs/README.md`, `activities/README.md`, and (where the course has them) `demos/README.md`,
  `slides/README.md`, `outline/README.md`, `assessments/README.md`, and the teaching guide) describes the
  same material. Treat divergence as a bug. Update only the indexes the course actually has.
- **Cross-link demos and activities back to the docs.** Each demo/activity README should end with a
  *Related reading* (or *Reinforces*) link to its paired doc chapter(s); each assessment ticket draws its
  questions from, and can link back to, its module's doc chapters.

## Writing style

- **Write for experienced readers.** Students are working developers; instructors are experienced
  trainers. Use plain, direct, professional prose, short paragraphs, and small runnable code blocks with
  results shown in `// comments`.
- **Assume the audience's stated starting point** (see the course profile): define jargon the first
  time it appears; don't assume knowledge the profile says they lack.
- **Every sentence earns its place.** Keep a sentence only if the reader needs it to do the task or to
  understand the concept. If deleting it loses nothing, delete it. Say each point once: no introduction
  that previews the body, and no recap that repeats it.
- **Instructor material is steps and facts.** Demo trails, prompt scripts, and guides say what to do,
  what to run, and what the result should be. They don't script what to say ("Say: …"), tell the
  instructor where to point or what to read aloud, explain why a step works as teaching ("key teaching
  beat", "that's the lesson"), or give classroom-management advice (praise, pacing, "protect the
  debrief").
- **Student material is instructions and outcomes.** Tasks, commands, **Expected:** results, and hints
  that solve a real sticking point. No praise or reassurance ("Nice work", "That's fine", "Don't
  worry"), no commentary on the course's design ("The refactor is the vehicle; the skills are…"), and no
  restating what the task already said.
- **No AI-style phrasing.** Avoid:
  - contrast setups used for effect: "It isn't X; it's Y", "X is the appeal, and it's also the trap";
  - slogans and aphorisms: "The cheapest steer is the one you never send", "Git is the safety net that
    never expires";
  - idioms and cute metaphors: "before your coffee's ready", "heroic diff", "stays in its lane", "that's
    a gift", "the payoff", "takes the pressure off", "rides along";
  - filler and signposting: "That's the point", "Here's the thing", "It's worth noting", "simply",
    "just";
  - intensifiers: "really", "actually", "truly", "exactly how";
  - rhetorical questions used as setups;
  - short declarative zingers: a brief sentence placed for punch rather than information, such as an
    opener ("No model wins on all four."), a closer ("The agent decided all of that."), a verdict
    ("That's the bug."), a maxim ("The issue *is* the brief."), or a fragment ("Not two of those.").
    Fold the point into the sentence that explains it, or cut it. Short sentences that state a specific
    fact or give an instruction are fine.
- **No em dashes.** Use a colon, a semicolon, commas, or parentheses, or split the sentence.
  Contractions are fine.
- **Code comments are different.** Comments and Javadoc in lab code explain intent and the non-obvious
  why, fully. This section governs prose, not code.
- **Windows-first platform voice** (see *Platform & tooling* below).

## Authoring conventions per artifact

Match the existing template exactly when adding a new file. The quickest and most reliable way to conform
is to **copy the nearest existing sibling and adapt it**. The profile names the concrete scheme, but the
files on disk are the ground truth.

### Doc chapter (`courseware/docs/…`)
- Single H1 title. Prose-first "textbook chapter" with `##`/`###` structure and `---` horizontal rules
  between major sections.
- Many small, focused fenced code blocks; show output/results as `// comments`.
- **No YAML front matter and no images.** End with a `## Summary` bullet list, and put nothing else
  after the body: no *Best Practices* or *Common Mistakes* sections restating it.
- File it under the numbering scheme the profile defines (flat `NN_topic-slug.md`, or `MM-topic-slug.md`
  inside a module folder) and add it to `docs/README.md` in reading order.

### Activity (`courseware/activities/…`)
- Follow the course profile's activity format. Two common shapes:
  - **Project-folder activities:** a folder with `README.md`, `package.json`, and `begin/`/`end/`/
    `solution/` directories (students work in `end/`; `begin/` is a pristine copy; `solution/` is the
    finished result). Cumulative activities inherit the previous activity's `solution/` as their `begin/`.
  - **Instruction-file activities:** a single `activity_NN.md` of steps that students carry out against a
    shared or scaffolded project (the finished reference living in the course's demo app).
- Optional `## Stretch goal` sections are **additive and must not be reflected in any committed `solution/`**.
- Content uses the **theme(s)** named in the course profile.

### Demo (`courseware/demos/…`)
- A runnable project the instructor performs, using the **theme** named in the course profile. Depending
  on the profile this is either **one self-contained project per activity** (mirroring that activity's
  concept) or **a single reference application** the activities build toward. Include a `README.md`
  (concept + the demo steps + how it relates to the activities, and a *Related reading* link to the doc)
  and keep it runnable (`npm start` / `ng serve`, and any tests green).

### Exit ticket (`courseware/assessments/module-NN-exit-ticket.md`)
- **One per module** (`NN` = the module number), plus an `assessments/README.md` indexing the suite. The
  count of tickets must equal the number of modules the profile defines.
- **Formative and non-punitive:** ~5 minutes, **not graded**, anonymous is fine. Never rank or score.
- Structure: an H1 title (`# Module <N> Exit Ticket: <Module Title>`), a scope + `~5 minutes · Not
  graded` line, then **Quick Recap** (exactly 3 questions: a mix of multiple
  choice, short answer, and one "explain in your own words", all **grounded in that module's actual
  docs**, with no invented content), a **Muddiest Point** prompt, a **Connect It** prompt (tie to the
  learner's prior work or the course's running project), and a **collapsed Instructor Answer Key**
  (`<details>`) that, for open-ended questions, says *what to listen for* rather than one right answer.
- Follow *Writing style*. Run at the **end of each module**, not per day.

### Slide deck (`courseware/slides/md/NN-Section-Name-Slides.md`; see *The build pipelines*)
- YAML front matter (`title`, `subtitle`, `author`) → title slide.
- Authored in a plain, tool-agnostic convention that the pipeline's `preprocess.mjs` maps to Marp:
  `#` = section-divider slide (title only); `##` = content slide (bullets/code/tables beneath it are its
  body). You do **not** hand-write Marp front matter or `---` separators; the preprocessor adds them.
- **No `---` rules, no images**: headings alone drive slide breaks. Keep bullets terse.
- **All content must fit on its slide.** Marp does not shrink to fit, so content taller than the slide is
  clipped. The theme comfortably holds ~9 bullets or a ~16-line code block; split an overflowing slide
  into two `##` slides. Verify by eye after regenerating (the rendered PDFs are the check).
- **Code/terminal blocks** are styled by the theme as bordered, smaller-monospace boxes. Use normal
  fenced code blocks with a language tag.
- **One deck per outline section.** Name files so they sort in outline order; the pipeline merges PDFs
  in filename order.

## Platform & tooling

- **Primary teaching platform is Windows.** Terminal examples default to **PowerShell**.
- **Runnable folders are small npm projects.** Static folders serve with `http-server` (`npm start`);
  script folders run with Node (`npm start`); Angular/CLI projects use `ng serve` / `ng test`.
- **Containers run on Docker Desktop** for the build pipelines (Docker Engine is fine on Linux). The
  image definitions are named `Dockerfile`; the `convert.*` wrappers call `docker` directly and fail
  fast with a clear message if Docker is missing or not running. Do not reintroduce podman.
- **Line endings:** files executed *inside* the Linux build containers (`entrypoint.sh`, `*.mjs`,
  `convert.sh`, `Dockerfile`) are forced to **LF** via each `utils/.gitattributes`. Do not let them
  become CRLF.

## The build pipelines (md → pdf)

The course has two **containerized `md → pdf` toolchains**: one for **slides**
(`slides/utils/`) and one for the **outline** (`outline/utils/`). Both are **file-driven**, share a
`marpteam/marp-cli` base image, and are built and run the same way with Docker:

```bash
./convert.sh              # macOS/Linux: build image (first run) + convert
./convert.sh --no-build   # re-convert only
```
```powershell
.\convert.ps1             # Windows (PowerShell 7+)
.\convert.ps1 -NoBuild    # re-convert only
```

- **Slides:** `slides/md/*.md` → *(preprocess.mjs)* → Marp → `slides/pptx/*.pptx` + `slides/pdf/*.pdf`
  → a merged all-decks PDF (filename set by `COMBINED_NAME` in `slides/utils/entrypoint.sh`). Theme lives
  in `slides/utils/courseware.css`.
- **Outline:** `outline/md/*.md` → *(marked + puppeteer-core / headless Chrome)* → `outline/pdf/*.pdf`.
- **Generated `pptx`/`pdf` outputs are never hand-edited**; edit the Markdown source and re-run the
  pipeline. Docker Desktop must be installed and running.

## Working rules for an agent editing this repo

1. **The outline is the source of record.** Its PDF (which the root `README.md` links to) is
   **generated** from the outline Markdown via the containerized toolchain: edit the `.md` and
   regenerate; **never hand-edit the PDF.** `docs/README.md`, the root `README.md` outline, and the
   folder `README.md` indexes are the maps. Reconcile them last.
2. **Conform to the nearest sibling.** Copy an existing file/folder of the same type and adapt; do not
   invent a new structure. *Authoring conventions per artifact* plus the course profile are the checklist.
3. **Keep the index tables in sync.** Any add/remove/renumber of a doc, activity, demo, assessment,
   slide deck, or outline section means editing every index that lists it (only those the course has).
   Divergence is a defect. Keep exactly one assessment ticket per module and keep the framing per-module
   (not per-day).
4. **Preserve the theme(s)** the course profile names (and any separation it requires).
5. **Preserve any cumulative activity chain** the profile describes.
6. **Keep content current:** verify version-specific claims with a quick web check against the course
   profile's currency baselines.
7. **Never hand-edit generated outputs** (`pptx/`, `pdf/`, `AGENTS.md`); edit the source and re-run the
   pipeline or assembler.
8. **Follow *Writing style*:** plain and direct, no instructor scripts or teaching commentary, no
   AI-style phrasing; define jargon on first use.
9. **Renumbering docs** touches the files (and their module folders, if any) and `docs/README.md`; docs
   are not referenced by number/path elsewhere. Renumbering an activity/demo means renaming its folder/file
   and updating its README index (and keeping any demo↔activity numbering the profile requires aligned).

## Adapting the standards to a course

- **Course-specific values** (title, audience, day layout, themes, currency, the repo map, numbering
  scheme, how demos/activities relate, filenames) live in `AGENTS.course.md`. **Cross-course conventions**
  live here in `standards/AGENTS.base.md`.
- After editing either source, regenerate the combined `AGENTS.md` with `standards/utils/assemble` (see
  `standards/README.md`). `CLAUDE.md` imports the generated `AGENTS.md`; the Copilot instructions point at
  it; Codex, Grok, Cursor, Gemini and other tools read `AGENTS.md` natively.
- When re-deriving a sibling course, **re-build the repository map, numbering scheme, and demo/activity
  model from what is actually on disk**, because courses differ structurally. Do not carry over structure that
  isn't present, and update the course profile before assuming any layout.
