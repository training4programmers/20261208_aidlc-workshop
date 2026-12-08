# Governance: Generated Code and Dependencies

## Introduction

Generated code enters the codebase at the implementation stage, so this is where a regulated firm's reviewers and auditors look for evidence: who approved each change, whether the change was small enough to review, what third-party code came with it and under which license, and whether any of it reproduces public code.

[Demo 03](../../demos/03-tasks-and-implementation/) implements CR-311 one reviewed task at a time in both tools. In [Activity 03](../../activities/03-tasks-and-implementation/) you record these checks in the **Governance check** section that ends `notes/03-implementation-log.md`.

---

## No Blind Acceptance

You approve each change the assistant makes, and the permission mode decides which changes wait for your approval:

| | Kiro | Copilot in VS Code |
|---|---|---|
| Approve each change (the labs) | **Supervised** | **Manual permissions** (the default) |
| Other modes | **Accept file changes** (formerly Autopilot), **Approve for me** (a model approves what no rule settles) | **Assisted permissions**, **Allow all**, and the **Autopilot** mode |

Your organization may set or restrict these modes. Whichever one applies, approve on evidence you produced yourself: the diff you read, the test run you made, the mutation you tried. A checked task box, a message that says the task is done, or a summary saying all tests pass records what the assistant believes it did. The pull request template asks for the evidence in one line: "I have read every changed line and can explain it."

Terminal commands need the same attention as file edits. A command can install a package, delete files, or change state that no checkpoint tracks. Read each one before you approve it, and deny anything the task doesn't need. In Kiro, command rules in `permissions.yaml` (deny takes precedence over ask, and ask over allow) can block a command such as `pip install` outright.

---

## Small Changes

One task per commit keeps each diff reviewable: a reviewer can read it in one sitting, a failing test points at one commit, and one task can be reverted without the others. In a team's repository, the branch history for CR-2048 after the last task reads like the task list:

```powershell
git log --oneline -6
# f05e18b CR-2048 task 5: docs
# 6c2a9f7 CR-2048 task 4: the daily-limit rule and its tests
# b83e0d4 CR-2048 task 3: load the total in submit
# 1d7f6c2 CR-2048 task 2: outbound total for a UTC day
# 9a0b311 CR-2048 task 1: daily limit in the tier policy
# e4c1a09 CR-2048: tasks
git show --stat 6c2a9f7
```

Check that each commit's file list matches the files its task names. If a task's diff is larger than the task describes, stop before you commit: undo the extra edits, or move the extra work into a new task and get the changed list approved. The lab folders have no commits, so in the labs each task's change is reviewed, and the tests pass, before the next task starts.

---

## New Dependencies and Their Licenses

### Why assistants add them

An assistant reaches for the library it has most often seen paired with a kind of work: Hypothesis for property-based tests, a time-freezing library for date tests, a mocking library for HTTP calls. A generated task list can make the dependency a task of its own: in a trial run on CR-2048 without limits in the prompt, Kiro's draft included "Set up property-based testing with Hypothesis". Each package brings code nobody on the team reviewed, the packages it depends on, and a license with obligations.

### How to spot them

Dependencies change in two files, so check both after every task. In a team's repository, Git shows any change:

```powershell
git diff --stat main -- pyproject.toml requirements.txt     # expect no output
```

In the labs, reject any proposed change to either file while you review each task.

`pyproject.toml` shows the direct dependency, and `requirements.txt` pins everything that came with it. Adding Hypothesis as a development dependency takes one line in the `dev` group of `pyproject.toml` and two pins in `requirements.txt`: `hypothesis`, and `sortedcontainers`, which it depends on. The earliest sign is in the terminal: a `pip install` the assistant asks to run, such as `.venv\Scripts\python -m pip install hypothesis`.

### The approval list and the CI check

Every direct dependency must be listed in `dependency-policy.toml` with its license, the approval date, and the reference of the architecture review board (ARB) decision that approved it, added in the same pull request as the dependency. `scripts/check_dependencies.py` enforces the list, locally and as the "Approved dependencies" step in CI, and prints the license each unapproved package declares:

```powershell
.venv\Scripts\python scripts/check_dependencies.py
# Direct dependencies without an approval in dependency-policy.toml:
#   - hypothesis (license: MPL-2.0)
# Remove the dependency, or record its approval in dependency-policy.toml.
```

The policy file names the licenses the bank accepts without legal review: MIT, BSD-2-Clause, BSD-3-Clause, Apache-2.0, ISC, and PSF-2.0. Any other license needs a legal review reference as well. Hypothesis is licensed under MPL-2.0, a file-level copyleft license, so adding it would need both an ARB decision and a legal review. The script checks direct dependencies only; read the `requirements.txt` diff for the packages that came in underneath.

An assistant asked to make CI pass may add an entry to `dependency-policy.toml` itself, and that entry claims an approval that doesn't exist. Treat any change to the file as a claim to verify against the ARB reference, and never accept an entry the assistant wrote.

For CR-2048 the answer is no new dependency: property-style cases use `pytest.mark.parametrize` (see [Generating and Judging Tests](03-generating-and-judging-tests.md)).

---

## Generated Code That Matches Public Code

A model can reproduce code from public repositories, most often when that code is long, well known, and copied in many places. Reproduced code can carry its original license obligations into your codebase.

GitHub Copilot has a policy for suggestions that match public code, which organizations set for the seats they assign. Under it, matches are either blocked, or allowed with code referencing, which tells you where a match came from and under which license. Find out which setting applies to your seat. If Copilot reports a match, decide by its license, the same way you would for a dependency, and record the decision.

Kiro has a comparable setting, **Code References: Reference Tracker** ("Allow Kiro to generate code with references"). It's off by default, administrators can turn it off for everyone, and when it's on, Kiro logs each reference in the Output panel under **code-references**. Find out which setting applies to you. Without a report from the tool, look for the signs in the diff: a long block that solves a general problem rather than the task's, comments or names from another project, or a copied license header. The CR-2048 changes are short and specific to this codebase, so the risk there is low; the governance check still says whether the tool reported a match.

---

## What to Record in the Governance Check

`notes/03-implementation-log.md` ends with a **Governance check** that a reviewer can verify against the code:

- **No blind acceptance:** what you rejected, undid, or steered, and which terminal commands you approved.
- **Small changes:** the number of tasks, each reviewed before the next started, each with passing tests.
- **Dependencies:** how you checked `pyproject.toml` and `requirements.txt`; for any package added, its license and approval reference.
- **Test data:** what the tests use.
- **Public code:** any match your tool reported, and what you did about it.

The section in Activity 03's Kiro solution:

```text
- No blind acceptance: I reviewed every hunk in Supervised mode and rejected one (the
  `datetime.now` call).
- Small changes: five tasks, one at a time, each reviewed before the next started.
- Dependencies: none added: no diff I accepted touched `pyproject.toml` or `requirements.txt`, and both
  are unchanged.
- Test data: the synthetic seed accounts only.
- Public code: none reported; Code References is off for my profile.
```

The Copilot solution's section makes the same points, and records that every edit was kept or undone after reading, that each terminal command was approved after reading it (Spec Kit's helper script at the start of each skill, and `.venv\Scripts\python -m pytest`), and that no response showed a code reference.

---

## Summary

- Approve each change on evidence you produced (the diff, your test run, a mutation), work in Supervised or Manual mode, and read each terminal command before approving it.
- Keep one task per commit, so each diff can be read, tested, and reverted on its own.
- Check `pyproject.toml` and `requirements.txt` after every task; `scripts/check_dependencies.py` fails CI for any direct dependency not approved in `dependency-policy.toml`.
- Licenses outside the accepted list (MIT, BSD-2-Clause, BSD-3-Clause, Apache-2.0, ISC, PSF-2.0) need legal review as well, as Hypothesis's MPL-2.0 would; never accept a policy entry the assistant wrote.
- Know your tool's public-code policy, decide any reported match by its license, and record all of it in the implementation log's governance check.
