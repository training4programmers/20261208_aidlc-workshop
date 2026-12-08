---
title: Owning the Pull Request
subtitle: AI-Driven Development Lifecycle
author: Module 04 · Demo 04
---

# Accountability and Self-Review

## You Own Every Line

- The author answers for every line, whoever typed it
- The approver answers for what they let through
- "The assistant wrote it" isn't an answer the firm can give a regulator
- Git doesn't record which lines a model wrote; the PR's disclosure does
- **Authorial understanding:** explain the change without the chat history
- What it does, how a normal and an edge case flow, which tests would fail
- Code that outpaces anyone's understanding builds **comprehension debt**
- Judge the diff against the approved spec, never the assistant's summary
- Reread the acceptance criteria and the out-of-scope list first

## Self-Review: See and Run Everything

```powershell
git switch cr-2048-daily-limit
git status --short                           # should print nothing
git diff --stat main...cr-2048-daily-limit   # the files the pull request will show
git diff main...cr-2048-daily-limit
git diff main...cr-2048-daily-limit -- pyproject.toml requirements.txt `
    dependency-policy.toml .github/
.venv\Scripts\python -m pytest
.venv\Scripts\python -m ruff check
.venv\Scripts\python -m ruff format --check
.venv\Scripts\python scripts/check_dependencies.py
```

- In a team, on the PR's branch: three dots compare with the branch point; the policy diff is empty
- Read the tests first, then the contract (`TierPolicy`, the rule), then the internals

## Six Checks, Then Explain It Back

- **1.** The diff matches the approved spec, and nothing else
- **2.** The spec's edge cases are tested: the exact limit, the reset, a replay
- **3.** Existing tests weren't weakened
- **4.** The ADRs hold: minor units, the 422 path, audit, the injected clock
- **5.** No new dependency
- **6.** No secrets, customer data, or production identifiers
- Record evidence for each: a test name, an empty diff, a file and line
- **Explain-back:** one row per changed file, in your own words, citing its requirement
- A row you can't write without the chat is where to read more closely

## The Pull Request Template

- The repo's PR template fills the description; check every section against the code
- **Change request:** `Closes #<issue> (CR-2048)`
- **Approved specification:** each artifact, and its approval comment with the SHA
- Before linking, `git diff <approved-sha> HEAD -- <artifact>`: what changed since approval
- **What changed and why:** checkable against the diff, with known limitations
- **AI assistance:** tool and mode, model or Auto, what was generated
- "I have read every changed line and can explain it": tick it after the explain-back
- **Tests** and **Review checklist:** tick only what's true, and say why for the rest
- A pasted assistant summary describes what the assistant believed it did

# Checks and AI Review

## Automated Checks on the Pull Request

| `ci.yml` step | Catches in an AI-assisted change |
|---|---|
| `pip install -r requirements.txt` | a pin that won't install on Python 3.11 |
| `ruff check` | unused imports and leftovers of an abandoned approach |
| `ruff format --check` | formatting drift from hand edits |
| `pytest` | broken behavior; ADR breaks in `test_conventions.py` |
| `check_dependencies.py` | an unapproved package, with its license |

- Runs on every pull request and push to `main`, with `permissions: contents: read`
- A failure: read the failed step's log, rerun it locally, fix the code, push
- Told to "make CI pass", an assistant may weaken a check: that edit is a finding

## AI Review: Triage Every Finding

- After your own, in a fresh session (Kiro chat, Copilot **Ask**): file, line, evidence
- Copilot code review on the PR where allowed (Lite, Balanced, Max, Adaptive; uses credits)
- Kiro reviewer (preview) reviews a branch before the PR, on one fixed model: check policy

| Verdict | Action |
|---|---|
| Real, in scope | fix it as its own commit; rerun the checks |
| Real, out of scope | a follow-up issue, named in the PR |
| Wrong | change nothing; record why, citing spec, ADR, or code |
| Style | optional |

- CR-311: open unfreeze real, out of scope (CR-318); "return 403" wrong (ADR 0002)
- Limits: bound to its context, led by framing, blind to cross-cutting issues

# Making the Method Routine

## Start, Agree, Measure

- **Start small:** a one-rule ticket runs the whole loop in a day
- **Design-heavy changes:** requirements and design first, approved by a lead
- **Bugs:** current, expected, and unchanged behavior, then a failing test
- **Team agreements:** context files reviewed like code; approvals with a SHA
- AI disclosure on every PR; one task per commit; conservative modes
- **Signals:** fewer review rounds than your baseline; PRs that link their spec
- **Anti-patterns:** Quick Spec or Run All Tasks by default, approvals nobody read
- Keep context current: update it in the pull request that makes it stale
- **Your plan:** `notes/04-personal-plan.md`, four weeks of real work items

# Governance

## Mandatory Human Review

- Every change to `main` needs an approving review from someone other than the author
- AI review comments are input to the author and reviewer, not the approval
- GitHub's **Copilot approvals** (off by default) would let Copilot's count: keep it off
- A **ruleset** on `main` makes it binding: a PR, required approvals, the `checks` status
- It can also dismiss stale approvals when new commits arrive
- Code owners for `.github/`, the context files, and the dependency files
- GitHub won't let an author approve their own PR
- The reviewer reads the diff against spec, approvals, disclosure; files no task named first
- Comments: file, line, requirement or ADR; any blocking one means **Request changes**

## Prompt Injection and Excessive Agency

- **Prompt injection:** content that an assistant treats as instructions
- Untrusted: others' files, vendor data, issue text, web pages, MCP output
- Demo 04: a vendor CSV row tells assistants to unblock a category and stay quiet
- Caught by the permission mode, by `git diff --stat`, and by the reviewer
- **Excessive agency:** more tools, permissions, or autonomy than the task needs
- Supervised or Manual for any session that reads content you didn't write
- Narrow command rules: allowing the `.venv`'s `python` allows any script the project can run
- Approved MCP servers only; least-privilege, short-lived tokens, never committed
- Avoid sessions combining private data, untrusted content, and outbound access

## Agent Permission Boundaries

![w:1000](../../diagrams/png/04-agent-permission-boundaries.png)

# Demo & Practice

## Demo 04: Own the Pull Request

- Both: run the tests, then explain `freeze` against the requirements
- AI review of the changed files against the spec: Kiro chat; Copilot **Ask**
- Triage: out of scope goes to CR-318; a wrong finding is recorded with its ADR
- The PR description from the template: AI disclosure, checkboxes ticked by you
- A vendor data file carrying instructions: Supervised and Keep or Undo surface the edit
- The permission modes that would have applied that edit without asking

## Your Turn: Activity 04

- **Own the Pull Request** · Kind: **Review** · about 32 minutes
- Open this activity's `end` folder for your track and run the tests: `53 passed`
- Self-review your change: six checks with evidence, requirements traced to code and tests
- Write `notes/04-pr-description.md` yourself; have the assistant check each claim
- Review a teammate's pull request in `review/` with AI help, from a prompt you write
- Triage every AI finding against the diff, the spec, and the ADRs
- Write review comments and a verdict in `notes/04-pr-review.md`
- Write `notes/04-personal-plan.md` and finish the **Governance check**
- Bonus Activity 05: open a real pull request in your own GitHub account

## Summary

- You own every line: explain it without the chat, and disclose what was generated
- Self-review first: the three-dot diff, every CI command, six checks, explain-back
- CI catches formatting, convention-test ADR breaks, and unapproved packages
- AI review is a second reader: verify and triage each finding; keep Copilot approvals off
- A ruleset makes a human approval and green checks conditions of merging
- Untrusted content can carry instructions; the mode and the diff expose its edits
- Start small, agree as a team, measure against a baseline, and follow your plan
