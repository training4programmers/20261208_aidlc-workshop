# Specs with Spec Kit and GitHub Copilot

## Introduction

GitHub Spec Kit adds the spec-driven stages to GitHub Copilot as a set of agent skills, with templates and helper scripts behind them. You run each skill from Copilot Chat, it writes Markdown into a feature folder under `specs/`, and the gate between stages is the point where you stop to review and approve before running the next skill.

In [Demo 02](../../demos/02-requirements-and-design/) the instructor writes `specs/001-card-freeze/` with Copilot and Spec Kit beside the Kiro run. In [Activity 02](../../activities/02-requirements-and-design/), Copilot-track students write `specs/001-daily-transfer-limit/` and approve the spec and the plan.

---

## Spec Kit in an Existing Repository

The CLI is `specify`, and the course uses version 1.4.0. A team adds Spec Kit to an existing repository by installing the CLI (`py -m pip install specify-cli==1.4.0`) and initializing in place:

```powershell
specify init --here --force --integration copilot --script py --non-interactive
git status --short
# ?? .github/skills/
# ?? .specify/
```

| Option | Effect |
|---|---|
| `--here` | Initializes the current directory instead of creating a new one |
| `--force` | Merges into a directory that isn't empty, without asking for confirmation |
| `--integration copilot` | Installs the GitHub Copilot integration (older guides show `--ai`, which was removed) |
| `--script py` | The skills run the Python versions of the helper scripts |
| `--non-interactive` | Asks no questions |

It adds two folders. `.github/skills/` gets one `speckit-<command>/SKILL.md` per skill. `.specify/` holds the templates, the scripts, `memory/constitution.md`, the init settings, and a `.gitignore` for machine-local state. In 1.4.0 it touched nothing else in the Payments service. The skills run the helper scripts with the Python that `specify init` found: the project's `.venv\Scripts\python.exe`, because that `.venv` existed when init ran (in a lab folder, the setup commands create it). An **Agent Folder Security** notice in the output suggests adding `.github/` to `.gitignore`; don't, because `.github/` holds the CI workflow and the pull request template, and the skills themselves belong in the repository. Commit the init on its own:

```powershell
git add .github/skills .specify
git commit -m "Add Spec Kit 1.4.0 with the Copilot integration"
```

You run none of these commands in the labs: the Copilot track's folders already hold the result, from Activity 01 on.

Run the skills in Copilot Chat using the built-in **Agent**, with **Manual permissions** (the default), so the scripts each skill runs wait for your approval. Type `/speckit-` to pick a skill. Older docs and blog posts, and parts of Spec Kit's own command reference, spell the commands with a dot, `/speckit.specify`; the skills use a hyphen, `/speckit-specify`.

Copilot can also load a skill on its own when a request matches the skill's description, without the `/` command. A team that wants a person to start every stage can initialize with `--integration-options="--no-model-invocation"`, which marks each skill for explicit use only.

---

## The Skills for Requirements and Design

| Skill | Stage | Writes |
|---|---|---|
| `/speckit-constitution` | Context (Module 1) | `.specify/memory/constitution.md` |
| `/speckit-specify` | Requirements | `spec.md`, `checklists/requirements.md`, `.specify/feature.json` |
| `/speckit-clarify` | Requirements | `## Clarifications` in `spec.md`, and the sections each answer affects |
| `/speckit-plan` | Design | `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md` |
| `/speckit-checklist` | Requirements quality, after the plan | A custom checklist in `checklists/` |
| `/speckit-tasks`, `/speckit-analyze`, `/speckit-implement` | Tasks and implementation (Module 3) | `tasks.md`, an analysis report, code |

Each skill loads the constitution you wrote in Module 1, so its principles are in context at every stage, alongside `.github/copilot-instructions.md`.

### `/speckit-specify`

Spec Kit doesn't create a branch per feature unless you add its optional git extension, so in a team you create the branch first (`git switch -c cr-2048-daily-limit`); the lab folders have no branches. Run the skill with the folder name and the caps:

```text
/speckit-specify SPECIFY_FEATURE_DIRECTORY=specs/001-daily-transfer-limit
CR-2048: Daily outbound transfer limit. Write the specification for this existing service from
the change request below. Use only the change request and this repository as
sources. At most 6 functional requirements. Leave out everything under "Out of scope". Mark the
open question NEEDS CLARIFICATION; don't answer it.

<the text of CR-2048>
```

`SPECIFY_FEATURE_DIRECTORY` fixes the folder; without it, the skill numbers the next folder under `specs/` and makes up a short name. The skill records the folder in `.specify/feature.json`, which the later skills read to find the active feature:

```json
{
  "feature_directory": "specs/001-daily-transfer-limit"
}
```

Spec Kit git-ignores that file (in `.specify/.gitignore`), so after a fresh clone a teammate recreates it. The lab folders hold it from Activity 02's solution on.

Two of the skill's instructions shape your review. It's told to make informed guesses where the input is unclear and list them under **Assumptions**, marking at most three points `[NEEDS CLARIFICATION]`; each assumption is a decision the assistant made, so read that section as closely as the requirements. When markers remain, the skill presents each one as a question with a table of options before it finishes, and waits; give the product owner's answer there as a custom answer, and the skill writes it into the requirement. It also writes `checklists/requirements.md` and ticks the items itself; those ticks are the assistant's self-check, and your review is separate.

The requirements come out as numbered functional requirements, plus user stories with Given/When/Then acceptance scenarios, edge cases, and success criteria:

```markdown
- **FR-004**: A daily-limit rejection MUST be a 422 problem with code `daily_outbound_limit_exceeded`
  whose detail states the amount remaining today, and MUST be stored and audited like other
  rejections.
- **FR-005**: A replay of an earlier request (same key and body) MUST return the stored result without
  evaluating the limit.
```

### `/speckit-clarify`

Run it after `/speckit-specify` and before `/speckit-plan`. It scans the spec for gaps, asks up to five questions one at a time, and offers a recommended answer to each, which you can accept by replying "yes". When the question belongs to the product owner, give the owner's answer instead, because accepting the recommendation means the assistant decided: reply with the letter of the matching option, or with the answer in five words or fewer, since the skill asks again when a reply is longer. Each answer goes into a `## Clarifications` section and into the requirements and scenarios it affects. From the Cards spec in Demo 02:

```markdown
## Clarifications

### Session 2026-11-17

- Q: Who may unfreeze a card frozen for suspected fraud? → A: Any caller for now; fraud-only unfreeze
  is a later change (CR-318).
```

### `/speckit-plan`

`/speckit-plan` is the design stage. It reads the approved spec and the constitution and writes several files, all of which the design review reads:

| File | Holds |
|---|---|
| `plan.md` | Summary, technical context, the Constitution Check, the source files that change, and Complexity Tracking |
| `research.md` | Each design decision with its rationale and the alternatives considered |
| `data-model.md` | Entities, fields, and validation rules; for CR-311, the new `frozen_reason` column and the card's state transitions |
| `contracts/` | The external interface; for CR-311, the two new endpoints and their 409 problems |
| `quickstart.md` | Commands that show the feature working end to end |

Give it the constraints and the cap:

```text
/speckit-plan Python 3.11 or later, FastAPI, Pydantic v2, SQLAlchemy 2.1 on SQLite. Follow the existing
patterns in src/payments/, the constitution, and the ADRs in docs/adr/. Keep plan.md to one page.
No new endpoint, table, or dependency unless a requirement needs one. Tests with pytest and
pytest.mark.parametrize; no property-testing library.
```

The **Constitution Check** is a gate in the plan template: it has to pass before research starts and is checked again after the design. Each principle gets a row, and a violation is either fixed or justified in the Complexity Tracking table. From the card-freeze plan in Demo 02:

```markdown
| Principle | Status |
|---|---|
| II. Problem details; declines stay 200 | PASS |
| III. Audited in the same transaction | PASS |
| IV. Injected clock (no time logic added) | PASS |
```

The assistant fills in that table, so each PASS is a claim to verify against the plan's files and the code: here, that the 409 refusals go through `CardStateConflict`, that `CardService` records `card.frozen` and `card.unfrozen` in the same transaction, and that nothing in the design reads the time.

### `/speckit-checklist`

`/speckit-checklist` generates a checklist for a topic you name. Its items are questions about the requirements themselves (whether they're complete, clear, consistent, and cover the edge cases), which Spec Kit calls "unit tests for English". The items test the spec, not the code, and the skill leaves them unticked for the reviewer:

```text
/speckit-checklist boundaries and rejection responses for the daily limit
```

---

## One Method, Two Tools

Kiro's spec workflow holds the gates itself and waits between documents. Spec Kit expresses each stage as one or more skills, and the gate is your decision not to run the next skill until the approval is recorded. The approval itself is the same in both: review and edit, then, in a team, commit, push, and comment on the change-request issue with the SHA, or in the labs, add an **Approved** line to your notes.

![Two columns mapping each stage to its Kiro and Spec Kit artifacts: context, requirements, design, tasks, and implementation](../../diagrams/png/02-kiro-and-spec-kit-artifacts.png)

*Figure: The same stages in both tools. Kiro writes one document per stage; Spec Kit runs one or more skills per stage and splits the design across several files.*

Three differences affect the review:

- **Requirement IDs.** Kiro numbers acceptance criteria under each requirement (2.1, 2.2); Spec Kit numbers functional requirements (FR-002) and adds Given/When/Then scenarios.
- **The design.** Kiro's design is one `design.md`. Spec Kit spreads it across `plan.md`, `research.md`, `data-model.md`, `contracts/`, and `quickstart.md`, and a decision can sit in any of them.
- **Conformance.** In Kiro the standards arrive through steering (`standards.md`), and the design in Activity 02's Kiro solution lists its conformance with each ADR. Spec Kit's plan template has a Constitution Check row for each principle.

---

## Summary

- `specify init --here --force --integration copilot --script py --non-interactive` adds `.github/skills/` and `.specify/` to an existing repository; a team runs it after creating the project's `.venv`, commits both, and ignores the suggestion to git-ignore `.github/`. The Copilot lab folders already hold its output.
- Run the skills as `/speckit-<command>` in Copilot's Agent with Manual permissions; older material uses the `/speckit.specify` spelling.
- `/speckit-specify` with `SPECIFY_FEATURE_DIRECTORY` writes `spec.md` and its checklist and records the active feature in the git-ignored `.specify/feature.json`; Spec Kit creates no branch, so a team creates one first.
- Read the spec's Assumptions as decisions, and answer open questions, whether `/speckit-specify` or `/speckit-clarify` asks them, with the product owner's answer rather than the recommendation.
- `/speckit-plan` writes the design across five artifacts with a Constitution Check gate; `/speckit-checklist` tests the requirements' quality, not the code.
- Both tools implement the same stages and the same approval record; they differ in requirement IDs, how the design is split, and how conformance is shown.
