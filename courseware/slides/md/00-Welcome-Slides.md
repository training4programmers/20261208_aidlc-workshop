---
title: Welcome to the AIDLC Workshop
subtitle: AI-Driven Development Lifecycle
author: Welcome and Setup
---

# Welcome

## What This Workshop Is

- A **method** for working with an AI coding assistant in an existing codebase
- The concepts behind it and practice in your own tool, rather than a feature tour
- One change request, **CR-2048**, taken from requirements to a pull request ready for review
- Four stages: **requirements**, **design**, **tasks**, **implementation**
- A human approval between each stage, recorded before the next stage starts
- The governance for each stage is taught with that stage
- The labs are Python and FastAPI; the course doesn't teach either

## The Day

| Block | Length | Module |
|---|---|---|
| 0 | 60 min | Welcome and setup |
| 1 | 75 min | From SDLC to AIDLC: Assistants, Agents, and Context |
| 2 | 75 min | Spec-Driven Development: Requirements and Design |
| 3 | 75 min | Implementation and Testing from a Spec |
| 4 | 75 min | Owning the Pull Request |

- Block 4 ends with the course wrap-up

## How Each Module Runs

- **Deck:** the concepts for one stage, about 12 minutes
- **Demo:** the instructor runs the stage in Kiro and Copilot side by side
- **Activity:** you run the same stage on the Payments service, in your tool, 30 to 35 minutes
- **Debrief:** about 8 minutes at the end of the block
- Each activity takes CR-2048 one stage further
- When you finish an activity, email your instructor

## Two Tools, One Method

| Stage | Kiro | GitHub Copilot + Spec Kit |
|---|---|---|
| Context | steering files | an instructions file and a constitution |
| Requirements, design | `requirements.md`, `design.md` | `spec.md`, `plan.md` |
| Tasks, implementation | `tasks.md`, one task at a time | `tasks.md`, one task at a time |
| Permissions all day | **Supervised** | **Manual** |

- **Spec Kit:** GitHub's open-source toolkit; its `specify` CLI adds `/speckit-*` skills
- The course pins Spec Kit 1.4.0; the Copilot track's folders already hold its skills

## Two Apps with the Same Shape

| | Payments service | Cards service |
|---|---|---|
| Used in | your activities | the instructor's demos |
| Where it runs | each activity's `end` folders | each demo's `live` folders |
| Domain | accounts, payments, ledger, tiers | cards, authorizations, merchant categories |
| Change request | CR-2048: Daily outbound transfer limit | CR-311: Freeze and unfreeze a card |

- Both: Python 3.11 or later, FastAPI, SQLAlchemy on SQLite, pytest, Ruff, pip
- Both carry four ADRs, convention tests, CI, a PR template, and a dependency policy

## Ground Rules for the Day

- **Organization account:** Kiro through your identity provider, Copilot on its seat
- **Synthetic data only**, in code, tests, and prompts: no customer data or credentials
- **Supervised** in Kiro, **Manual permissions** in Copilot, all day
- The terminal only sets up each lab folder and runs its tests; Activities 01 to 04 use no git and no GitHub
- Files change in the editor or through the assistant
- **Never open `$HOME\aidlc-class` in your tool**, only an `end` folder: the assistant would read the solutions
- Read the activities on GitHub.com

## Where Each Activity Starts

- Each activity has `kiro` and `copilot` folders, each with `begin`, `end`, and `solution`
- `begin` is the previous activity's `solution`; `end` is a copy of `begin`, and you work there
- If you don't finish, move on with the class: the next activity starts from its own `begin`
- `<track>/solution/` is one good answer: look at it after you finish, not before
- Output varies between runs: compare what your files cover, not their wording
- Nothing is committed: the folders stay on your machine

## Before Module 1

- Read the course offline: open `$HOME\aidlc-class\index.html` in a browser (or the class repo on GitHub.com)
- Activities are in `activities\`; reference reading is in `docs\`, one folder per module
- Have one real, non-sensitive work item in mind to use the method on afterward
- Next: Module 1, From SDLC to AIDLC
