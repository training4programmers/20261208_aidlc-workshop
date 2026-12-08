# Accountability and Self-Review

## Introduction

At the end of Module 3, CR-2048 is implemented: five approved tasks, each reviewed, each with green tests. What remains is the pull request, where a colleague decides whether the change reaches `main`, and before anyone else reads the change, you review it yourself.

In [Demo 04](../../demos/04-own-the-pull-request/) the instructor reviews the card-freeze change (CR-311) in both tools and drafts its pull request description, and in [Activity 04](../../activities/04-own-the-pull-request/) you review CR-2048 on the Payments service and write its description yourself, recording the review in `notes/04-self-review.md` and the description in `notes/04-pr-description.md`. Activity 04 opens no pull request; the bonus [Activity 05](../../activities/05-open-a-real-pull-request/) opens one in your own GitHub account.

![The traceability chain from the change request through requirements, design, tasks, and commits to the pull request, checked by CI and a human reviewer](../../diagrams/png/02-traceability-chain.png)

*Figure: The pull request closes the traceability chain: the change request leads to requirements, design, and tasks, each task to a commit, and the pull request links them all before CI and a human reviewer check it.*

---

## You Own Every Line

Three parties touch an AI-assisted change: the assistant that generated most of it, the author who directed and accepted it, and the reviewer who approves it. Only the two people are accountable: the author for what they submitted, whoever or whatever typed it, and the approver for what they let through. When an internal auditor asks months later why a payment was rejected, the question goes to the author, and "the assistant wrote it" isn't an answer the firm can give a regulator.

The author makes each commit on the branch, so nothing in Git records which lines a model generated; the pull request's AI-assistance section is where you disclose it.

The standard to hold yourself to is **authorial understanding**: you know the change as if you'd written it. Without the chat history, you can say what the change does, how an ordinary payment and an edge case flow through it, why it's built this way, what would break if someone changed it, and which tests would fail. Code that arrives faster than anyone's understanding of it builds **comprehension debt**: parts of the service that only the assistant can explain.

---

## Restate the Spec Before You Read the Diff

Judge the diff against the approved spec, never against the assistant's summary of what it did. Open the approved artifacts and the change request:

| | Kiro | Copilot + Spec Kit |
|---|---|---|
| Requirements | `.kiro/specs/daily-transfer-limit/requirements.md` | `specs/001-daily-transfer-limit/spec.md` |
| Design | `design.md` in the same folder | `plan.md` and `data-model.md` |
| Tasks | `tasks.md` | `tasks.md` |

Reread two things before you look at code: the acceptance criteria, which you'll look for in the code and the tests, and the out-of-scope list. CR-2048 excludes per-customer limits, notifications, concurrent submissions, and totals across currencies, so code for any of them in the diff is a finding even when it works.

---

## Get the Whole Diff

In a team, the pull request will show every change on the branch since it left `main`, so review that same view. From the repository's folder:

```powershell
git switch cr-2048-daily-limit
git status --short                          # should print nothing
git diff --stat main...cr-2048-daily-limit  # files changed on the branch, with line counts
git diff main...cr-2048-daily-limit         # the changes themselves
```

The three-dot form compares the branch with the commit where it left `main`, which is the comparison GitHub shows on a pull request. An untracked file (`??`) or an uncommitted edit appears in neither diff, and won't be in the pull request until you commit or delete it. The lab folders have no Git history, so Activity 04's README lists the files CR-2048 changed, and you open each one in the editor.

Check the file list before you read a hunk. For CR-2048 the app changes are five files in `src/payments/`, two test files, and the three docs task 5 names (`docs/ARCHITECTURE.md`, `README.md`, `CHANGELOG.md`), plus the spec and your notes; find out why any other file is there. Paths that change what runs or what's allowed later should show no differences:

```powershell
git diff main...cr-2048-daily-limit -- pyproject.toml requirements.txt dependency-policy.toml .github/
# no output: no dependency, policy, or workflow change
```

Read the tests first (`tests/test_daily_limit.py` states the behavior), then the contract (the new `TierPolicy` field and the rule), then the internals (the repository query and `PaymentService.submit`).

---

## Run the Checks Yourself

An assistant's report that all tests pass describes a run you didn't see. Run the same checks CI runs, in your own terminal:

```powershell
.venv\Scripts\python -m pytest
.venv\Scripts\python -m ruff check
.venv\Scripts\python -m ruff format --check
.venv\Scripts\python scripts/check_dependencies.py
# the reference answer reports 53 passed; the other three report no problems
```

A green run shows that the code and its tests agree; check 2 and check 3 cover whether the tests check the right things. [Automated Checks with GitHub Actions](03-automated-checks-with-github-actions.md) covers what each command catches.

---

## The Self-Review Checklist

Work through six checks:

| # | Check | What to look for in CR-2048 |
|---|---|---|
| 1 | The diff matches the approved spec and nothing else | Every hunk maps to a task; no renames, reformatting, extra helpers, or features the tasks don't name; nothing from the out-of-scope list |
| 2 | Edge cases from the spec are tested | A payment that reaches the limit exactly, the reset at 00:00 UTC, rejected and incoming payments not counting, a replay after the limit, the per-tier limit lookup |
| 3 | Existing tests weren't weakened | No changed expected values, removed assertions, or skipped tests in the existing test file the change touched, `tests/test_payment_rules.py` |
| 4 | The ADRs hold | Amounts are integer minor units (0001); the rejection uses the existing 422 problem path (0002); it's audited in the same transaction (0003); "today" comes from the injected clock (0004) |
| 5 | No new dependency | `pyproject.toml` and `requirements.txt` unchanged; `check_dependencies.py` passes |
| 6 | No secrets or real data | Synthetic accounts only; no tokens, names, or account numbers in code, tests, logs, or anything you pasted into a prompt |

`tests/test_conventions.py` checks two of the ADR rules mechanically (no `datetime.now()` outside `clock.py`, no float or `Decimal` amounts); the audit and problem-response rules you check by reading the service code. Record evidence for each result: a test name, an empty diff, or a file and line. While you read new strings and comments for check 6, also look for text addressed to an AI assistant; [Governance: Mandatory Review, Prompt Injection, and Permissions](05-governance-review-prompt-injection-and-permissions.md) explains why.

---

## Explain It Back

For each changed file, write one line in your own words, with the chat closed: what changed and why, citing the requirement it implements. For the CR-311 change in Demo 04, the rows for the authorization rule, the service, and their tests could read:

```markdown
| File | What changed and why |
|---|---|
| `services/authorization_rules.py` | `card_must_not_be_frozen` declines with `card_frozen`, right after `card_must_be_open` (Req 2) |
| `services/card_service.py` | `freeze` and `unfreeze` refuse invalid state changes with their own 409 codes and audit both actions; `close` clears the reason (Req 1, 3, 4, 5) |
| `tests/test_authorization_rules.py` | a parametrized case: a frozen card declines with `card_frozen` (Req 2) |
| `tests/test_card_freeze.py` | each requirement through the API, including the three 409s and both audit events |
```

The full table also has rows for `models.py`, `schemas.py`, and `api/cards.py`. On the Copilot track the rows cite the Spec Kit IDs (FR-001 to FR-005) and the constitution's principles instead. A row you can't write without opening the chat, or a file that maps to no requirement, is where to read more closely. To test the table, give a fresh chat your table and the changed files, ask what you've got wrong (with file and line), and verify each correction against the code.

---

## Confirm What Was Approved Is What Was Built

In a team, each approval comment on the change request cites the commit that held the artifact when it was approved. Before you link an approval in the pull request, compare that commit with the branch, one artifact at a time:

```powershell
git diff <approved-sha> HEAD -- .kiro/specs/card-freeze/tasks.md
# for CR-311: only the [x] marks Kiro set as each task finished
```

An empty diff means the branch holds the approved version. For each difference, decide: a change that alters no requirement, decision, or task (such as those marks) is acceptable as it is; one the reviewer should know about goes in the pull request description; and a change to what was agreed needs a new approval comment that cites the new SHA.

The lab has no approval commits to compare, so Activity 04 checks the same question from the other end: you trace each requirement to the code that implements it and the test that checks it.

---

## Write the Pull Request Description

The repo's `.github/pull_request_template.md` fills in the description when you open the pull request on GitHub.com. Check every section against the code before you submit it; a description drafted from the assistant's summary describes what the assistant believed it did. In Activity 04 you write the description yourself in `notes/04-pr-description.md` from the same template, and in the bonus Activity 05 you paste it into a real pull request.

- **Change request:** `Closes #<number> (CR-2048)`, with the change request's issue number, links the issue and closes it when the pull request merges. The lab has no issue, so there you write `CR-2048: Daily outbound transfer limit`.
- **Approved specification:** a path for each artifact and the approval comment that cites its commit SHA, so the reviewer can confirm that what was approved is what was built (in the lab, the paths).
- **What changed and why:** a few sentences the reviewer can check against the diff, including known limitations and their follow-ups.
- **AI assistance:** the tool and permission mode, the model (or Auto, when the tool chose it), what the assistant generated, and what you wrote or edited. The box "I have read every changed line and can explain it" is a statement you sign, so tick it after the explain-back.
- **Tests** and **Review checklist:** tick a box when it's true; when it isn't, leave it unticked and say why.

Demo 04's Kiro description for CR-311, in part:

```markdown
Known limitation (out of scope in CR-311): any caller can unfreeze a card frozen for suspected fraud.
Follow-up: CR-318.

## AI assistance

- Tool: Kiro (spec workflow, Supervised mode)
- Model: Auto
- Generated with the assistant: requirements, design, tasks, code, tests, this description; edited and
  reviewed by me.
- [x] I have read every changed line and can explain it.
```

On the Copilot track the tool line reads `GitHub Copilot in VS Code (Agent, Manual permissions) with Spec Kit 1.4.0`. Known limitations often come out of the AI review in [AI-Assisted Review and Its Limits](02-ai-assisted-review-and-its-limits.md), so finish the description after that review.

To test the description, give a fresh chat that changes no files (Kiro in Supervised mode, or Copilot's **Ask**) the description, the spec, and the changed files, and ask it to list each sentence or ticked box they don't support, with the file and line. Decide each objection against the code yourself, and tick a box only when you've confirmed it.

---

## Summary

- The author is accountable for every line, whoever typed it, and the approver for what they let through; authorial understanding means you can explain the change without the chat history.
- Review against the approved spec and its out-of-scope list; in a team, use the three-dot diff the pull request shows, with nothing uncommitted.
- Run the tests, Ruff, and the dependency check yourself before you trust any report of a green run.
- Work through the six checks, from "matches the spec and nothing else" to "no secrets or real data", and record evidence for each.
- Write an explain-back table that maps each file to the requirement it implements, then fill in the template's change request, approval links, and AI-assistance disclosure, and check every sentence and ticked box against the code.
- Before you link an approval, compare its commit with the branch (`git diff <approved-sha> HEAD -- <artifact>`), and decide whether each difference is acceptable, named in the description, or needs a new approval; the lab traces each requirement to its code and test instead.
