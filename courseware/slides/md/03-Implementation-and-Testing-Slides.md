---
title: Implementation and Testing from a Spec
subtitle: AI-Driven Development Lifecycle
author: Module 03 · Demo 03
---

# Tasks

## What a Good Task Looks Like

- **One reviewable change:** one purpose, a diff you can read in about ten minutes
- **Ordered by dependency:** the query before the service that calls it
- **Tests inside the task:** it isn't done until its tests pass
- **Cites requirements:** together the tasks cover every one
- **Names files:** the list you compare the diff against
- **Green after every task:** each task updates the existing tests it breaks
- The task list is the last artifact approved before the assistant edits code
- CR-2048 in five: tier policy, outbound total, total in `submit`, rule and tests, docs

## Cap the Generated List

- Trial runs on CR-2048 without caps: Kiro 9 tasks, Spec Kit 14 in five phases
- **Setup and Polish phases:** "configure linting" in a repo that has Ruff
- **A task per test**, or all tests at the end: code committed untested
- **Optional tests:** Kiro's `*` sub-tasks; Spec Kit adds tests only when asked
- **A new library:** "Set up property-based testing with Hypothesis"
- Cap it in the prompt: at most 5 tasks, tests inside each, no new dependency
- Check the order, the named files, and that every requirement is cited
- A task beyond the design, such as a new table, goes back to the design approver
- In a team, commit the approved list alone, then comment on the issue with the SHA

## Kiro and Spec Kit Task Lists

| | Kiro | Copilot + Spec Kit |
|---|---|---|
| Written by | Kiro, after the design is approved | `/speckit-tasks`, with the caps |
| Format | numbered tasks and sub-tasks | `- [ ] T003 [P] [US1] description` |
| Traces to | `_Requirements: 2.1, 2.2_` | `(FR-002, FR-004)` at the line's end |
| Grouping | tasks, sometimes checkpoints | phases, from Setup to Polish |
| Coverage check | a coverage question in a new chat | `/speckit-analyze` |

- `/speckit-analyze` is read-only: graded findings plus a coverage table
- Judge each finding: a verdict, and the line in the artifacts or code that decides it

# One Task at a Time

## The Implementation Loop

![w:1000](../../diagrams/png/03-one-task-at-a-time.png)

## One Task in Each Tool

| | Kiro | Copilot + Spec Kit |
|---|---|---|
| Mode | **Supervised** | **Agent**, **Manual permissions** |
| One task | **Start task** on the next unchecked task | `/speckit-implement` scoped to one ID |
| Not for gated work | **Run All Tasks** (parallel waves) | `/speckit-implement` over every task |
| Each change | accept, reject, or **Revert changes**; deny shell file writes | **Keep** or **Undo**; skip commands that rewrite files |
| Undo | checkpoint **Restore** (Git, in a team repo) | **Undo** or **Restore Checkpoint** (Git, in a team repo) |

- `/speckit-implement Implement only T003, mark it [X] in tasks.md, and stop.`
- Then read the full test run and check the box; in a team, commit with the task ID

## Steering Back to the Design

```text
CR-311 task 1, the rule appended to the end of DEFAULT_RULES:
card_must_not_be_frozen is last, so a frozen card over the cap declines
with over_authorization_cap. Move it directly after card_must_be_open,
keep the rest, and finish task 1 only.

CR-311 task 1, the card() helper changed so a failing case passes:
Undo the change to the card() helper. The design makes frozen a card
status: check ctx.card.status, and keep the test as it was.
```

- Step in on an unnamed file, a system-time call, a new dependency, an edited test or helper
- Check placement against the spec: a test written from the code shares its mistakes

# Tests That Mean Something

## Meaningful Tests

- Expected values come from the acceptance criteria, never the code
- Test through the API: the 422, the stored payment, the audit event
- **Outcomes:** status, problem `code` and `title`, a `detail` with what remains
- **Boundaries:** the exact limit, one minor unit over, 23:59:59 and 00:00:00 UTC
- **Side effects:** the stored rejection and its `payment.rejected` event
- `FrozenClock` (the `clock` fixture) moves only on `clock.set()` or `clock.advance()`
- Property-style cases use `pytest.mark.parametrize`; no new library
- **Synthetic data only:** the seed accounts and `payment_body()`
- No Luhn- or IBAN-valid numbers: DLP scanning can block the file or the push

## Break It on Purpose

```python
# src/payments/services/payment_rules.py
if ctx.debtor_outbound_today_minor + ctx.amount_minor > limit:     # original
if ctx.debtor_outbound_today_minor + ctx.amount_minor >= limit:    # mutant
```

```powershell
.venv\Scripts\python -m pytest -q   # expect failures; record which ones
# undo the edit in the editor (Ctrl+Z, then save)
.venv\Scripts\python -m pytest -q   # 53 passed
```

- If nothing fails, add the smallest test that would, its expected value from the spec
- Also read every change to `tests/`: no loosened assertions or new skips

# Governance

## No Blind Acceptance, Small Changes

- Approve on evidence you produced: the diff you read, your test run, your mutation
- A checked box or "all tests pass" records what the assistant believes it did
- Read each command before approving it; deny `pip install` or deletes
- Kiro: a deny rule in `permissions.yaml` can block `pip install` outright
- **Small changes:** one task at a time, read and tested alone; in a team, one commit each
- The changed files match the ones the task names (in a team: `git show --stat <commit>`)
- **Public code:** Copilot's policy blocks matches, or allows them with code referencing
- Kiro: **Code References: Reference Tracker**, off by default; decide a match by its license
- No report: look for long generic blocks, other projects' names, license headers

## New Dependencies and Their Licenses

- Assistants reach for familiar libraries: Hypothesis for property tests is common
- After each task, no change to `pyproject.toml` or `requirements.txt` (in a team: `git diff --stat main`)
- `requirements.txt` shows what came underneath: `hypothesis` also brings `sortedcontainers`
- Each direct dependency needs an approved entry in `dependency-policy.toml`
- `check_dependencies.py` enforces it in CI and names each package's license
- MIT, BSD-2-Clause, BSD-3-Clause, Apache-2.0, ISC, PSF-2.0 need no legal review
- Hypothesis is MPL-2.0: it would need an ARB decision and a legal review
- Never accept a policy entry the assistant wrote: it claims an approval nobody gave
- CR-2048 adds none: `pytest.mark.parametrize` covers the property-style cases

# Demo & Practice

## Demo 03: Tasks and Implementation

- Kiro `tasks.md`; Copilot `/speckit-tasks` then `/speckit-analyze`; four tasks each
- Review: model and rule first, then the service, the endpoints, and the docs
- Task 1: Kiro **Start task** (Supervised); Copilot "Implement only T001" (Manual)
- Read each hunk; steer a new rule that lands at the end of `DEFAULT_RULES`
- Copilot: ask for `hypothesis`; take the parametrized option, deny a `pip install`, **Undo** a `pyproject.toml` edit
- The remaining tasks one at a time, each reviewed, ending with every test passing
- Kiro: remove the new rule from `DEFAULT_RULES` and watch the frozen-card tests fail

## Your Turn: Activity 03

- **Tasks and Implementation** · Kind: **Build** · about 35 minutes
- Open this activity's `end` folder for your track and run the tests: `42 passed`
- Approve at most five tasks: Kiro `tasks.md`, or `/speckit-tasks` and `/speckit-analyze`
- Decide which existing tests each task breaks; the task names and updates them
- Kiro: the test that would fail for each criterion; Copilot: a verdict per analyze finding
- One task at a time: Kiro **Start task** (Supervised), Copilot one task ID and its files
- After each: the diff checklist, no dependency change, the test run, a log row
- Break a CR-2048 rule of your choice: predict the failing tests, run, record, undo
- Finish the log's **Governance check**

## Summary

- At most five tasks, in dependency order, each with its tests, files, and requirements
- `/speckit-analyze` checks the artifacts for gaps; in Kiro, ask for the coverage map
- One task per pass: **Start task** or a scoped `/speckit-implement`, never **Run All Tasks**
- Read every hunk and the test run before the next task; in a team, commit with the task ID
- Steer with the problem, the rule that decides it, what to keep, and where to stop
- Meaningful tests assert outcomes, boundaries, and side effects; break code to prove it
- No dependency without an approval in `dependency-policy.toml`; synthetic data only
