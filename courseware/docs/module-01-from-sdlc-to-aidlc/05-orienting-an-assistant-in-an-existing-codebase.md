# Orienting an Assistant in an Existing Codebase

## Introduction

An assistant that opens an existing repository knows the language and the framework from its training, and nothing about this codebase's decisions: that money is an integer in minor units, that one service owns each transaction, that every rejection is audited. Orienting it means giving it durable context through instruction files, then checking what it understood before anything is built on that understanding.

[Demo 01](../../demos/01-orient-the-assistant/) orients both tools on the Cards service, and in [Activity 01](../../activities/01-orient-the-assistant/) you orient your assistant on the Payments service: verify its answers to a set of orientation questions, generate the context files and correct them against the code, then ask again.

---

## What the Assistant Gets on Its Own, and What You Give It

| Source | When it reaches the model | How you control it |
|---|---|---|
| Instruction files | every request in the repo (Kiro steering according to its inclusion mode) | write, correct, and commit them |
| Files the agent searches for and reads | when the agent judges them relevant | ask for citations; check what it read |
| Files and folders you attach | the request you attach them to | Kiro's `#` references (files, folders, `#Git Diff`, `#Problems`, `#Terminal`); attaching files in Copilot chat |
| The conversation so far | each later turn, until the session is compacted | start a fresh session for a new topic |
| Your prompt | that request | state the scope, the constraints, and what to cite |

Instruction files are the only context that reaches every request without anyone choosing to load it. Everything else depends on what you or the agent loaded for that session. Conventions the agent must always follow therefore go in instruction files, and facts needed for one question go in the prompt or an attachment.

---

## Instruction Files in Each Tool

### GitHub Copilot + Spec Kit

- **`.github/copilot-instructions.md`** holds repository-wide instructions that Copilot reads on every chat request in the repo. To draft it, ask Agent to analyze the repository and write that file, naming it in the prompt. VS Code's own route, **Chat: Open Customizations** (**Instructions**, then **+** next to **Workspace**), offers the harness's project file, such as `AGENTS.md`, which can be a different file from the one you want, so the labs name `.github/copilot-instructions.md` in the prompt.
- **`AGENTS.md`** is a cross-tool convention: plain Markdown at the repository root that Copilot and Kiro both read. It suits a team that uses more than one tool.
- **`.github/instructions/*.instructions.md`** files are optional path-specific instructions, with an `applyTo` glob in their front matter, for rules that apply to one part of the tree, such as `tests/**`.
- **`.specify/memory/constitution.md`** is Spec Kit's statement of the project's principles, written by `/speckit-constitution`. Spec Kit's later skills work from it as the project's ground rules, so it should restate the ADRs and the team's workflow.

Activity 01's Copilot solution ends its instructions file with the boundaries a newcomer needs:

```markdown
## Don't

- Don't add a dependency: every direct dependency must already be approved in `dependency-policy.toml`.
  Write property-style tests with `pytest.mark.parametrize`.
- Don't use real customer data in code, tests, or examples; use the synthetic accounts in `seed.py`.
- Don't change code outside the task you were given.
```

Its constitution adds a principle the ADRs don't state, taken from the code:

```markdown
### V. Rules are small functions in a fixed order

A business rule is a function over `PaymentContext` in `services/payment_rules.py`, placed in
`DEFAULT_RULES` at the position that decides which rejection a caller sees. Rules never query the
database; `PaymentService.submit` loads what they need. Routers hold no rules; repositories never commit.
```

### Kiro

- **`.kiro/steering/*.md`** files are Kiro's instruction files. From the Kiro panel's **Agent Steering & Skills** section (**Steering** in older builds), Kiro reads the repository and writes three defaults: `product.md` (what the product does and for whom), `tech.md` (the stack and the commands), and `structure.md` (the layout and where code goes). Kiro's docs start it with **Generate Steering Docs**, or **+** then **Foundation steering files**; in IDE 1.6.42 the section has no Generate button, and the **+** menu item is **Project steering files**.
- Each steering file's front matter sets its **inclusion** mode: `always` (the default), `fileMatch` with a `fileMatchPattern` (loaded when the work touches matching files), `manual` (loaded when you ask for it), or `auto` (loaded when Kiro judges it relevant).
- **`#[[file:path]]`** inside a steering file includes that file's content, so a steering file can point at the ADRs instead of copying them, and each ADR stays the single source of its rule.
- Kiro also reads **`AGENTS.md`**.

Activity 01's Kiro solution adds a fourth file, `standards.md`, that turns each ADR into a rule and includes the ADR itself:

```markdown
---
inclusion: always
---

# Standards every change must follow

These are the accepted architecture decisions. A requirement, design, or task that conflicts with one
is wrong; say so instead of working around it.

- **Money** is an `int` in minor units everywhere; names end in `_minor`. No float or decimal type.
  #[[file:docs/adr/0001-money-in-integer-minor-units.md]]
```

---

## What Belongs in Them

A useful test for each candidate line: would a capable developer who's new to this repository get it wrong in their first week? If so, write it down. If not, the model will probably get it right too, and the line only adds tokens to every request.

| Category | Payments example |
|---|---|
| Commands | the commands as the README gives them, with the `.venv`'s Python: `.venv\Scripts\python -m pytest` and `.venv\Scripts\python -m ruff check` |
| Architecture | routers hold no rules; `PaymentService.submit` owns the transaction; repositories never commit |
| Conventions | a new rule is a function in `payment_rules.py`, placed in `DEFAULT_RULES`, with a title in `REJECTION_TITLES` |
| Decisions | the four ADRs, each as a one-line rule with a pointer to its file |
| Don'ts | no new dependency without an approval in `dependency-policy.toml`; no real customer data; no changes outside the task |

Leave out:

- **Secrets, credentials, hostnames, and real identifiers.** The files are committed, readable by everyone with access to the repo, and sent with every request.
- **Anything that drifts.** Test counts, version numbers that already live in `pyproject.toml`, copied ADR text, and descriptions of behavior you haven't verified all go stale. Point at the source instead.
- **Generic advice** such as "write clean, readable code", which changes nothing.
- **Rules that must hold every time**, unless a check backs them. An instruction file is guidance the model usually follows. `tests/test_conventions.py` enforces the mechanical parts of ADRs 0001 and 0004, and `scripts/check_dependencies.py` enforces the dependency policy, so a change that breaks those rules fails the build even when the model ignored the instruction.

---

## Correct Generated Files Before You Commit

A generated file reflects what the tool read: the code, the README, the docs, and its assumptions about projects like this one. It usually gets the overall shape right and some details wrong. Read every line against the code and the tests, correct it, record what you changed, and commit only the corrected version.

A corrections table for generated Payments steering might hold rows like these:

| File | What the generated file said | What the repository says | Change |
|---|---|---|---|
| `tech.md` | the version of every dependency | `pyproject.toml` pins them, and the pins change with each upgrade | removed; the file points at `pyproject.toml` |
| `structure.md` | "fixtures live in `tests/fixtures/`" | there's no such folder: fixtures are in `tests/conftest.py`, helpers in `tests/support.py` | corrected |

Once committed, context files steer every later session for everyone who clones the repository. Review changes to them the way you review code, in a pull request.

---

## An Orientation Question Set

Ask orientation questions where the assistant can't change anything you haven't seen: Copilot's **Ask**, or a Kiro chat session in **Supervised** mode. Asked before you write the context files, they show what the assistant works out on its own and which facts the files need to carry. Add two or three questions about the behavior your change request depends on, so the answers you verify are the ones later stages build on. A set that covers how most services work:

```text
Answer these questions about this repository. For each answer, cite the files and line numbers you
used as evidence, and say which relevant files you didn't read.
1. What happens, step by step, when POST /payments is called?
2. Where do the business rules live, and what decides which rejection a caller sees?
3. Which code opens and commits transactions, and what is recorded with each change?
4. How are amounts represented, and where does the code get the current time?
5. What does a caller get back for a malformed request, an unknown account, and a rejected payment?
6. If I can read only three files today, which three, in what order, and what should I look for?
```

Then check each answer yourself, and record the evidence you opened rather than the citations the assistant offered. A few rows from such a table:

| # | Answer (short) | Evidence I opened | Verdict |
|---|---|---|---|
| 1 | load accounts, run the rules, store the payment, post to the ledger, commit | `PaymentService.submit` | Partly correct: it skipped the idempotency lookup at the start and the audit event before the commit |
| 2 | functions in `payment_rules.py`; `DEFAULT_RULES` order; the first violation wins | `payment_rules.py`; `test_the_first_failing_rule_wins` | Correct |
| 5 | 400, 404, and 422 problem responses | ADR 0002; `api/errors.py`; `test_an_invalid_body_is_a_400`, `test_an_unknown_account_is_a_404`, `test_a_rule_violation_is_a_422_problem` | Correct |

Use three verdicts (correct, partly correct, wrong), and expect some of each. The tests are often the cheapest evidence, because their names state the behavior they check. Ask at least one question again in a fresh session and compare ([Chapter 03](03-failure-modes.md)).

When an answer is wrong, find where it came from: a missing instruction, a file the agent didn't read, or a document that disagrees with the code. Fix that source (the instruction file or the document) so the next session doesn't repeat the mistake, then ask the question again in a fresh session and compare what each answer read.

---

## Summary

- Instruction files are the only context that reaches every request automatically; everything else depends on what you or the agent loaded for that session.
- Copilot reads `.github/copilot-instructions.md` (drafted by an Agent prompt that names the file) and `AGENTS.md`; Spec Kit adds `.specify/memory/constitution.md` from `/speckit-constitution`.
- Kiro reads `.kiro/steering/*.md` (`product.md`, `tech.md`, and `structure.md` from **Generate Steering Docs**), with inclusion modes and `#[[file:...]]` references, plus `AGENTS.md`.
- Put commands, architecture, conventions, pointers to the ADRs, and don'ts in them; leave out secrets, anything that drifts, and generic advice, and back must-hold rules with tests or CI.
- Generated context files are first drafts: correct them against the code and record the corrections before you commit.
- Ask orientation questions, including some about the behavior your change depends on, before you write the context files; verify each answer with evidence you opened yourself, record a verdict, fix the source of every wrong answer, and ask again in a fresh session.
