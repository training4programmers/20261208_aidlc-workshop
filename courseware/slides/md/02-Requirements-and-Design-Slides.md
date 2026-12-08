---
title: "Spec-Driven Development: Requirements and Design"
subtitle: AI-Driven Development Lifecycle
author: Module 02 · Demo 02
---

# Exploratory or Spec-Driven

## Two Ways to Ask for a Change

- **Exploratory prompt:** the intent in a sentence; the assistant decides the rest
- Suits spikes, questions about the code, throwaway code, small local edits
- In each, nothing depends on the output, or one small diff shows every decision
- **Spec-driven:** requirements and a design, written and approved before code
- Suits business rules, money, audit, access, or time handling, and open questions
- Also work across sessions, people, or tools, and anything an auditor may ask about
- A spike can settle a design question: keep the answer in the design, delete the code

## One Prompt for CR-311

- "Add freeze and unfreeze to cards": code that imports and looks right; no router registered
- Reads the system time with `datetime.now()`, bypassing the injected `Clock` (ADR 0004)
- Assigns `frozen_at`, which isn't a column, so nothing is stored
- Accepts any `reason` string, defaulting to `"lost"`, and never stores it
- Writes no audit event and doesn't capture the caller (ADR 0003)
- Freezes a closed card; unfreeze sets any card back to `active`
- Adds no decline rule, so a frozen card's purchases are still approved
- Changes state and commits in the router, and has no tests
- Answers the open question (who may unfreeze a fraud freeze) by letting anyone

# One Method, Two Tools

## The Four Stages and Their Gates

![w:1000](../../diagrams/png/02-four-stages-and-gates.png)

## Kiro: A Requirements-First Feature Spec

- **Feature spec, Requirements-First:** requirements, then design, then tasks
- Kiro stops after each document for approval; **Supervised** holds each file edit for review
- Files in `.kiro/specs/<name>/`: the three documents, plus `.config.kiro`
- Always-included steering, `standards.md` among it, is in context as Kiro writes
- Prompt: CR and repo as sources, at most 6 requirements, nothing out of scope
- The open question listed for the product owner; stop after `requirements.md`
- Fix small things in the editor; leave Markdown Review comments for rewrites
- Read every revision before you approve
- **Quick Spec** writes all three files with no gates: shown only as the counter-example

## Kiro: EARS Acceptance Criteria

```markdown
- **Frozen_Card**: a card whose status is `frozen`.

1.1 WHEN an Agent freezes an active card with a Freeze_Reason, THE Cards_Service
    SHALL set its status to `frozen`, store the reason, and return the card.
2.1 WHILE a card is a Frozen_Card, THE Cards_Service SHALL decline every
    authorization with `card_frozen` and the reason "The card is frozen."
4.1 IF an Agent freezes a closed card, THEN THE Cards_Service SHALL respond
    with 409 `card_closed`.
```

- One trigger or condition, one response: a test sets up one and asserts the other
- Glossary terms keep one meaning; the numbers are the IDs the design and tasks cite

## Spec Kit: Specify and Clarify

- `specify init` adds `.github/skills/` and `.specify/`; the Copilot folders already hold them
- Run the skills in **Agent** with **Manual permissions**; older docs write `/speckit.specify`
- In a team repo, create the branch yourself: Spec Kit doesn't make one per feature
- `SPECIFY_FEATURE_DIRECTORY=specs/001-card-freeze` sets the folder
- `.specify/feature.json` records the active feature; Spec Kit git-ignores it
- `/speckit-specify` writes `spec.md`; read **Assumptions** as the assistant's decisions
- An open question can come from `/speckit-specify` itself, as a table of options
- `/speckit-clarify` asks up to five questions, each with a recommended answer
- Give the owner's answer (an option, or five words or fewer); "yes" lets the assistant decide

## Spec Kit: Plan and the Constitution Check

- `/speckit-plan` is the design stage: it reads the approved spec and the constitution
- Writes `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`
- Prompt: stack, patterns, constitution, ADRs; one page; no new table or dependency
- **Constitution Check:** a row per principle, before research and again after design
- A violation is fixed, or justified in the Complexity Tracking table
- Each PASS is the assistant's claim: confirm it in the plan's files and the code
- `/speckit-checklist` tests the requirements themselves and leaves its boxes for you

## Kiro and Spec Kit Artifacts

![w:1000](../../diagrams/png/02-kiro-and-spec-kit-artifacts.png)

# Review and Governance

## Reviewing Requirements and Design

| # | Requirements | Design |
|---|---|---|
| 1 | every rule in the CR maps to a requirement | every requirement has a component or step |
| 2 | testable: one condition, one outcome | follows the existing rule pattern |
| 3 | boundaries explicit: the limit, a new day | time from the injected clock (ADR 0004) |
| 4 | nothing out of scope | no new endpoint, table, or dependency |
| 5 | open questions answered by the owner | problem path for errors; rejections audited |
| 6 | terms defined once, used consistently | tests named per requirement |

- "Handle invalid states appropriately" names no outcome: one criterion per refusal
- An unrequested requirement, such as a notification, is unapproved scope: remove it

## Approval as a Record

- In a team: **review** against the checklist, **edit**, **commit** it alone, push, **record**
- The record: the approver's comment on the change-request issue, citing the SHA
- The SHA pins a version: `git show <sha>:<path>` reproduces it later
- Changed after approval: a new commit and a new approval comment
- Status lines and ticked boxes aren't approvals; the assistant never approves
- **Segregation of duties:** product owner for requirements, architect or lead for design
- Authors don't approve their own work
- **In the lab:** you play each role and write an **Approved:** line in your notes
- Each stage is cheaper to fix than the next; later stages build on every error

## The Traceability Chain

![w:1000](../../diagrams/png/02-traceability-chain.png)

## Conformance with the Architecture

| Layer | Kiro | Spec Kit |
|---|---|---|
| The assistant's context | `standards.md` with `#[[file:…]]` | constitution principles |
| The design gate | the design's conformance section | the plan's Constitution Check |
| Automated checks | `test_conventions.py`, `check_dependencies.py`, Ruff | the same |
| The pull request | the template's review checklist | the same |

- A conflict with a standard: fix the design, or return the requirement to its owner
- An outdated standard changes first, in its own reviewed change, such as a new ADR
- Record the decision: Kiro's conformance section; Spec Kit's `research.md`

# Demo & Practice

## Demo 02: Requirements and Design

- One exploratory prompt's freeze code, and what's wrong with it
- Kiro Requirements-First spec and Copilot `/speckit-specify`, with CR-311 in the prompt
- Review: one criterion per refusal, out-of-scope requirements deleted
- The open question: answered in Kiro's chat, and through `/speckit-clarify` in Copilot
- The approval: the prompt that starts the design
- Design: Kiro `design.md`, Copilot `/speckit-plan` with its Constitution Check
- Review against the ADRs: `CardService` owns the change, and no new table

## Your Turn: Activity 02

- **Requirements and Design** · Kind: **Build** · about 35 minutes
- Open this activity's `end` folder for your track and run the tests: `42 passed`
- Write each prompt from its parts: Kiro `daily-transfer-limit` or `/speckit-specify`
- Before reading the draft, list the boundary cases CR-2048's rules imply
- Review with six checks; give the product owner's answer (Copilot: `/speckit-clarify`)
- Before reading the design, work out the codes for payments that break two rules
- Design: Kiro `design.md` or `/speckit-plan`; evidence for each of six checks
- Record each approval in `notes/02-spec-review.md` before the next stage starts
- Finish the notes with a **Governance check**

## Summary

- Spikes, questions, and throwaway code suit a prompt; business rules get a spec
- Four stages, each an artifact a person approves before the next starts
- Kiro: a Requirements-First Feature spec, EARS criteria, a gate after each file
- Spec Kit: the specify, clarify, and plan skills, with you holding each gate
- Cap the output; the assistant lists open questions and their owner answers them
- In a team, an approval is the owner's comment on the issue, citing the commit SHA
- Each artifact cites the one before; the design shows conformance with each ADR
