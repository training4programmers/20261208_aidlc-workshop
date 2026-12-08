---
name: review-course
description: Review the AIDLC workshop courseware for accuracy and currency against the official product docs and the lab apps, a technical trainer's voice (no AI phrasing, narration, short zingers, or em dashes in prose), and activities that give the programmer new work rather than repeating their demo. Runs the validations harness, launches course-reviewer agents per slice in parallel, verifies and merges their findings, and writes a report with finding IDs to .claude/reviews/ for /fix-course. Use when asked to review, audit, or check the course, a module, a file, or the changed files.
argument-hint: "[all | 1-4 | cross | currency | changed | <path>] [accuracy] [voice] [pairs]"
---

# Review the course

Arguments: `$ARGUMENTS`

You coordinate the review; the `course-reviewer` agent (`.claude/agents/course-reviewer.md`) does the
reading. Don't edit any file during the review.

## 1. Work out the scope and the checks

Blank arguments mean `all`.

| Argument | Slices to launch |
|---|---|
| `all` | `currency`, `module 1` to `module 4`, and `cross`: six agents, each reading its whole slice and the web |
| `1` to `4`, `module 2`, `m2` | that module |
| `cross` | the cross-cutting material |
| `currency` | the currency baseline |
| `changed` | the slices that own the files changed since the last commit (`git status --porcelain`, untracked files included), each told to review only those files |
| a file or folder path | the slices that own it, told to review only that path |

`accuracy`, `voice`, and `pairs` narrow the checks; without any of them, run all three. `pairs` applies
only to module slices.

For `changed` and paths, a file belongs to the slice whose list below includes it. A change to the
Currency section of `AGENTS.course.md` belongs to `currency`. Files in `.claude/`, `standards/`,
`AGENTS.md`, and the validations code aren't reviewed. If nothing in scope changed, say so and stop.

## 2. The slices

**Module N** (`0N` below). Review:

- `courseware/docs/module-0N-*/*.md`
- `courseware/slides/md/0N-*-Slides.md`
- `courseware/demos/0N-*/README.md` and its `assets/`
- `courseware/activities/0N-*/README.md`, `README-kiro.md`, `README-copilot.md`, its `assets/`, and
  `*/solution/notes/` (for module 4, also `*/solution/review/` and
  `courseware/activities/05-open-a-real-pull-request/README.md`)
- the block N rows and sections of `courseware/instructor/TEACHING-GUIDE.md`

Context: both tracks' `completed/` for demo 0N (and `start/`, where it begins) and `solution/` (and
`begin/`) for activity 0N; both apps' `src/` and `tests/`; for
N > 1, the earlier activities' track READMEs.

**Cross-cutting** (`cross`; checks `accuracy` and `voice`). Review:

- the root `README.md` and the index READMEs in `courseware/docs/`, `demos/`, `activities/`,
  `slides/`, `outline/`, `diagrams/`, and `validations/`
- `courseware/slides/md/00-Welcome-Slides.md`
- `courseware/instructor/TEACHING-GUIDE.md` outside the module blocks, and `DEPLOYMENT-GUIDE.md`
- `courseware/setup/*.md` and the messages in `courseware/setup/check_setup.py`
- `courseware/outline/md/*.md`
- both apps' `README.md`, `CHANGELOG.md`, `docs/ARCHITECTURE.md`, `docs/adr/*.md`, and
  `.github/pull_request_template.md`, for voice and realism (the planted statements are deliberate)

Context: the module folders, so the index tables can be checked against them.

**Currency.** The Currency section of `AGENTS.course.md`; both apps' `pyproject.toml` and
`.github/workflows/ci.yml`; `.github/workflows/validations.yml`; the Teaching Guide's *Product checks
before each delivery*.

## 3. Start the harness and the agents together

Send these in one message:

1. The validations harness, from the repo root with Bash and `run_in_background: true`:
   - for `all` or a module: `uv run --project courseware/validations pytest courseware/validations -q`
   - for `cross`, `changed`, or a path: `uv run --project courseware/validations pytest
     courseware/validations/test_links_and_style.py courseware/validations/test_integrity.py -q`
   - for `currency` alone: skip it.
2. One Agent call per slice, with `subagent_type: "course-reviewer"`, all in the same message so they
   run in parallel. Each prompt is the agent's brief:

   ```text
   Slice: module 2
   Review: <the slice's files, or only the changed files or the path within it>
   Context: <the slice's context files>
   Checks: accuracy, voice, pairs
   Date: <today>
   Leave product facts the baseline already covers to the currency slice; verify the claims it doesn't.
   ```

Wait for every agent and the harness to finish. Don't report or predict a result that hasn't arrived.

## 4. Verify and merge

An agent states a mistaken finding as confidently as a correct one, so check before passing findings on:

1. **Harness.** Each failing test becomes a finding at the top: the test id, the assertion, the file.
2. **Spot-check.** Open the cited line of every high finding, and the source behind every currency
   **changed** item; confirm the quote exists and the problem holds. Drop what doesn't hold, and mark
   what you couldn't confirm as unconfirmed. For each voice pattern, check a sample of its hits.
3. **Carry currency changes into the course.** For each **changed** item, Grep the courseware for the
   terms the currency agent listed and attach every location that needs updating, plus
   `AGENTS.course.md`.
4. **Deduplicate.** Merge findings that cite the same text and keep the clearest fix. A fact two slices
   state differently becomes one `inconsistent` finding naming both places.

## 5. Write the report

Write the full report to `.claude/reviews/<YYYY-MM-DD>-<scope>.md` (git-ignored; `/fix-course` reads
it). Add `-2`, `-3` to the name if the file exists. Give every finding an ID, numbered in order within
its prefix: `H` high (any category), `C` currency, `A` accuracy, `P` demo and activity, `V` voice. Write
full repo-relative paths in backticks, never Markdown links, and never the em dash character itself
(write U+2014): the validations harness scans every Markdown file on disk.

```markdown
# Course review: <date> (<scope>)

**<n> high, <n> medium, <n> low.** Harness: <result>.

## High findings
- `H1` **[high, <category>] <one-line title>**
  - Where: `path:line`, `path:line`
  - Text: "<exact quote>"
  - Problem: <what's wrong, with the evidence>
  - Fix: <the change>

## Currency
<what was confirmed unchanged, then:>
- `C1` **[medium, changed] <title>** <source URL, the new fact, the files to update>

## Accuracy
### <Module N | All demos | Cross-cutting>
- `A1` **[medium, <category>]** `path:line`: <problem>. Fix: <change>.

## Demo and activity
### Pair 0N: <verdict> (`H8` when the verdict is high)
<the task table>
- `P1` **[medium, repeat]** `path:line`: <the repeat>. New work: <the change, its minutes, and whether
  a solution/ folder changes>.

## Voice
### <Narration | AI-style phrasing | Short declarative zingers | Dashes>
- `V1` **[medium]** `path:line`, also `path:line`: "<quote>". Fix: "<rewrite>" or cut.

## Fix log

| ID | Outcome | Files | Notes |
|---|---|---|---|
```

## 6. Reply

Open with one line: counts of high, medium, and low findings, and the harness result. Give the report's
path. Then list the harness failures, the high findings, and the currency changes, each with its ID, a
clickable `[file:line](relative/path#Lline)` link, the problem, and the fix. If the report has fewer than
about 15 findings, list them all; otherwise summarize the medium and low findings by section and
pattern.

Finish by asking which findings to fix, and name the command: `/fix-course <IDs>`, or a severity,
section, or `module N`.
