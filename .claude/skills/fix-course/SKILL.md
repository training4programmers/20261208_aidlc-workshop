---
name: fix-course
description: Apply findings from a review-course report to the AIDLC workshop courseware. Selects findings by ID, severity, section, or module; asks the user about any finding that needs a decision; splits the work into packages with disjoint files and launches course-fixer agents in parallel; then reviews their diffs, runs the assembler, the slide and outline pipelines, and the full validations harness, and records each outcome in the report's fix log. Never commits without being asked.
argument-hint: "[<report path>] [<IDs> | high | medium | low | currency | accuracy | pairs | voice | module N | all]"
---

# Fix the course

Arguments: `$ARGUMENTS`

You coordinate; `course-fixer` agents (`.claude/agents/course-fixer.md`) make the edits. Don't commit or
push unless the user asks.

## 1. Load the report

- `/review-course` writes reports to `.claude/reviews/` (git-ignored). Use the report path in the
  arguments if there is one, otherwise the newest file there. If there's none, say so, suggest
  `/review-course`, and stop.
- Every finding has an ID: `H` high, `C` currency, `A` accuracy, `P` demo and activity, `V` voice. The
  **Fix log** at the end of the report records earlier runs; findings logged as `fixed` or
  `no_change_needed` are closed.
- Run `git status --porcelain`. If files the selected findings touch have uncommitted changes, list them
  and ask whether to continue, since the fixes would mix with that work.

## 2. Select the findings

| Argument | Selects |
|---|---|
| IDs, such as `H1 A12 V3`, or a range such as `A1..A9` | those findings |
| `high`, `medium`, `low` | the open findings at that severity |
| `currency`, `accuracy`, `pairs`, `voice` | the open findings in that section; `pairs` includes the `H` findings that are pair verdicts |
| `module N` | the open findings located in module N's docs, deck, demo, or activity |
| `all` | every open finding |
| nothing | show the open findings as counts by section and severity, and ask what to fix |

Words combine: `module 2 voice` selects module 2's voice findings.

## 3. Settle decisions before any edit

Read every selected finding in full. Ask the user with AskUserQuestion (up to four questions per call;
name the finding IDs in each question) when a finding:

- offers alternatives ("or", "pick two", "Either"), and the choice changes what students do or what
  a `solution/` folder holds;
- redesigns an activity task (most `P` findings): ask once per pair, showing the proposed new work and
  its minutes, with the options apply all, apply some (the user names which), or skip;
- is a judgment call, or is marked hands-on or unverified: ask for the decision or the observed
  behavior, or skip it.

A finding with a single, mechanical fix needs no question. Record every answer; it goes into the brief.

## 4. Plan the packages

- Start from each finding's locations, then add the files its change will ripple into: the other track's
  README, the deck slide, `solution/` notes, and every file that states the same fact
  (Grep for the quoted term or number).
- Group findings so packages own disjoint files: two findings that touch the same file go in the same
  package. A natural split is one package per module (docs, deck, demo, activity), one for
  setup, deployment, the outline, and the cross-cutting indexes, and one for `AGENTS.course.md` and the
  base apps. Give the Teaching Guide to one package; the others hand their Teaching Guide edits back
  under *Needs another file*.
- Use at most six packages. A small selection is one package.
- Tell the user the plan in a few lines (packages, finding IDs, follow-ups), then start.

## 5. Launch the fixers

One Agent call per package, with `subagent_type: "course-fixer"`, all in one message so they run in
parallel. Each brief:

```text
Package: <name>
Report: .claude/reviews/<file>
Findings: <each finding pasted in full from the report, with its ID>
Decisions: <the user's answers by ID, or "none">
Files you own: <list>
Files other packages own: <list>
```

Wait for every fixer to finish. Don't report or predict a result that hasn't arrived.

## 6. Review and finish

1. **Review every diff** (`git diff`). For each finding a fixer marked `fixed`, confirm the edit resolves
   it and follows the decision. Look for edits outside the findings, a change made in one track but not
   the other, an em dash or a zinger in new text, and minutes or word counts that no longer add up. Fix
   small problems yourself; send larger ones back to the same fixer with SendMessage.
2. **Apply the hand-offs** listed under *Needs another file*, yourself or with one more fixer.
3. **Regenerate what the edits made stale:**
   - `AGENTS.course.md`: run `standards/utils/assemble.ps1` and check that `AGENTS.md` changed only
     where expected.
   - A dependency pin in a `pyproject.toml`: run
     `uv run --project courseware/validations python courseware/utils/pin_requirements.py`, then
     `sync_stages.py`.
   - A deck in `courseware/slides/md/`: run `courseware/slides/utils/convert.ps1` (add `-NoBuild` once
     the image exists; Docker Desktop must be running). The harness in step 4 then fails on any
     slide whose words aren't on its PDF page (`test_generated.py`): split an overfull slide and
     convert again.
   - Outline or handout Markdown in `courseware/outline/md/`: run `courseware/outline/utils/convert.ps1`.
   - A diagram: don't regenerate it here; report it.
   - If Docker isn't running, skip the pipelines and list the outputs left stale.
4. **Run the full harness**: `uv run --project courseware/validations pytest courseware/validations -q`.
   Fix failures the edits caused; report any that were there before.
5. **Log the outcomes.** Append one row per finding to the report's **Fix log** table (ID, outcome,
   files, notes on the decision taken or the follow-up left). Create the table if it's missing.

## 7. Report

Open with one line: the count of each outcome and the harness result. Then:

1. **Fixed**, by package: each finding ID with a clickable `[file:line](path#Lline)` link and a line on
   the change.
2. **Not fixed**: skipped findings with the reason, and decisions still needed, as questions.
3. **Follow-ups for people**: hands-on product checks; demo folders to rehearse again when a demo's
   `completed/` changed; outputs left stale.
4. `git diff --stat`.

Suggest `/review-course changed` to review the edited files, and ask whether to commit. Commit only
when asked, on `main`, with no co-author trailer (`AGENTS.md`).
