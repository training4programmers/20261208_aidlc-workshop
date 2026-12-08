---
title: "From SDLC to AIDLC: Assistants, Agents, and Context"
subtitle: AI-Driven Development Lifecycle
author: Module 01 · Demo 01
---

# Assistants and Agents

## Assistant and Agent

- **Assistant:** responds to you; you decide what to apply
- **Agent:** works toward a goal with tools, in a loop
- **Plan** a step, **act** with a tool, **observe** the result, **repeat**
- Tools: search the repo, read and edit files, run the tests
- It stops when it judges the goal met, at a limit, or to ask you
- It knows only what it read
- Each step is another model request over a growing context
- Actions have effects: permission settings decide what waits for you
- Kiro runs the loop in chat and specs; Copilot in **Ask**, **Plan**, and **Agent**

## The Developer's Role

- **Author of intent:** what must be true, the constraints, each prompt's scope
- An open question nobody answers gets answered by the assistant
- **Reviewer:** every artifact is a draft; check it against code, tests, and ADRs
- The approval gates make that review happen at each stage
- **Accountable owner:** your name is on the commit and the pull request
- Approvals stay with people: product owner, architect or lead, reviewer
- Git, pull requests, CI, and human review all stay in place

## From AI-Assisted to AI-Driven

![w:1000](../../diagrams/png/01-ai-augmented-to-ai-driven.png)

## Where "AI-DLC" Comes From

- **AWS AI-DLC** is the source of the term: Inception, Construction, Operations
- Open-source `awslabs/aidlc-workflows` now has five phases; no lab uses it
- Kept here: the AI proposes, and people validate before work moves on
- Applied to one change request in four stages, each approved by a named person

| Stage | Kiro | Copilot + Spec Kit | Approved by |
|---|---|---|---|
| Requirements | `requirements.md` | `spec.md` | product owner |
| Design | `design.md` | `plan.md`, `data-model.md` | architect or lead |
| Tasks | `tasks.md` | `tasks.md` | tech lead |
| Implementation | code and tests | code and tests | PR reviewer |

# Failure Modes

## Hallucination

- A confident statement that isn't true, in the tone of a correct one
- **Invented APIs:** `to_minor()` fits `domain/money.py`; only `format_minor` exists
- **Invented helpers:** a `make_account()` test fixture that doesn't exist
- **Invented facts:** "a rejection notifies the customer"; nothing sends notifications
- **Confident misreadings:** the right file, the wrong conclusion
- Over the tier maximum and the balance: `amount_over_tier_maximum` wins
- An answer of `insufficient_funds` there misreads the `DEFAULT_RULES` order
- Misreadings cost most: they cite a real file and sound checked
- Tests catch invented imports; invented config keys and flags fail only when used

## Non-Determinism and Context Limits

- **Non-determinism:** the same prompt can get a different answer
- Causes: sampling, different files read, history, Auto choosing another model
- One answer proves little; ask again in a **fresh session**, memory off, and compare
- Compare the answers and the files each one cited
- **Context limits:** the model sees only its context window, and keeps no memory
- What fills it: instruction files, what retrieval found, what survived compaction
- The usual failure: an answer about a file the agent never opened
- Copilot: expand **Completed *n* steps** at the top; Kiro: watch the files it reads
- Prose documents can drift from the code; when they disagree, trust the code

## Verify Claims with Evidence

```text
Answer from the source code and tests only. For each statement, cite the file
and line numbers. If you didn't read a file, say so instead of describing it.
```

| Claim | Evidence I opened | Verdict |
|---|---|---|
| Over both limits: `insufficient_funds` | `DEFAULT_RULES`, the rules tests | Wrong |
| `domain.money.to_minor` parses amounts | `domain/money.py` | Wrong |
| Amounts are integer minor units | ADR 0001, `test_conventions.py` | Correct |

- Code and tests decide behavior; ADRs and docs state intent; the answer is a lead
- A **Wrong** row shows which context the assistant lacked

# Modes and Models

## Copilot: Ask, Plan, Agent

- **Ask** answers about the code without editing: the safe choice for orientation
- **Plan** proposes steps; its **Review Plan** card offers **Implement Plan** or Autopilot
- **Agent** edits files and runs commands; Spec Kit's `/speckit-*` skills run here
- **Session Target:** **Copilot**; permissions: **Manual permissions**, all day

| Level | What happens |
|---|---|
| **Manual permissions** (default) | commands not already allowed wait for you; you keep or undo each edit |
| **Assisted permissions** | a model approves the calls it judges low-risk |
| **Allow all** | tool calls run without asking |

- **Autopilot** is a separate mode: it keeps working across turns; the permission level still applies

## Kiro: Chat Sessions, Specs, and Modes

- **Chat session:** questions and small changes; `#` adds files, `#Git Diff`, `#Terminal`
- **Plan mode:** a read-only planning agent; the plan stays in the chat
- **Spec:** a Feature or Bugfix spec in `.kiro/specs/<name>/`, one file at a time
- **Quick Spec** and **Run All Tasks** skip the reviews: counter-examples only

| Mode | What happens |
|---|---|
| **Supervised** (the course) | you accept or reject each file change |
| **Accept file changes** | applied without asking (formerly Autopilot) |
| **Approve for me** | a model approves what no rule settles |

- Supervised asks before each command; a deny rule in `permissions.yaml` (under `~/.kiro/`) still blocks
- Checkpoints undo file edits; shell commands and MCP changes aren't tracked

## Auto, Model Choice, and Cost

- Two kinds of "auto": **Auto model selection**, and autonomous **permission modes**
- Copilot: **Auto** picks one enabled model; **Copilot Fusion** can use several (record its effort)
- Kiro: to keep processing on named models, approve only those and leave **Auto** off the list
- Auto with Manual or Supervised permissions is a common, safe combination
- Tiers: **fast** (patterns), **balanced** (everyday), **frontier reasoning** (ambiguity)
- Choose from your organization's approved list, and record the model or Auto
- Agent sessions cost more: each loop step resends the growing context
- Copilot: **AI Credits**, 1 credit = $0.01; 1,900 a month on Business, 3,900 on Enterprise
- Kiro: **credits** with a per-model multiplier; Free's 50 a month are too few

# Orienting the Assistant

## Instruction Files in Each Tool

| | Kiro | Copilot + Spec Kit |
|---|---|---|
| Files | `.kiro/steering/*.md` | `.github/copilot-instructions.md` |
| First draft | **Generate Steering Docs** | an Agent prompt that names the file |
| Defaults | `product.md`, `tech.md`, `structure.md` | one instructions file |
| The ADRs | `standards.md` with `#[[file:…]]` | `.specify/memory/constitution.md` |
| Scoping | inclusion modes, such as `fileMatch` | `*.instructions.md` with `applyTo` |

- Both tools also read `AGENTS.md`, a cross-tool file at the repo root
- The only context that reaches every request without anyone loading it
- `/speckit-constitution` writes the constitution; later skills work from it

## Generate, Then Correct

- Keep a line if a capable newcomer would get it wrong in week one
- **Put in:** commands, layers, conventions, pointers to the ADRs, don'ts
- **Leave out:** secrets, hostnames, anything that drifts, generic advice
- A rule that must hold needs a check behind it: `test_conventions.py`, CI
- A generated file gets the shape right and some details wrong
- Example: `tech.md` listed every version pin; `pyproject.toml` already holds them
- Read every line against the code and tests; fix, record, then commit
- Ask orientation questions in Copilot **Ask** or a Supervised Kiro chat
- A wrong answer: fix its source (instruction file or document), then ask again

# Governance

## Governance Before the First Prompt

- **Prompts:** the whole context window leaves your machine, not only what you type
- **Fine:** repo code and docs, synthetic data, the change request
- **Never:** customer data, credentials, `.env` contents, production identifiers
- **Account:** data terms follow it; check Kiro's **Telemetry and Content**; memory off in both
- **Without approval:** Supervised or Manual; commands carry the most risk
- A permission mode decides when you're asked; it isn't a sandbox (both tools offer one)
- **Models and cost:** the approved list and the budget are your organization's
- **Shared context:** instruction files, specs, and notes are committed and visible
- MCP servers and integrations widen what the agent reaches; no lab uses MCP

# Demo & Practice

## Demo 01: Orient the Assistant

- Both tools: the sign-in, the model (**Auto**), and **Supervised** or **Manual**
- Kiro: **Generate Steering Docs**, then a `standards.md` that includes each ADR
- Copilot: an Agent prompt for the instructions file, then `/speckit-constitution`
- Review each draft, then a correction prompt that cites files and lines
- Five questions with evidence in a fresh session
- Watch for: what a declined authorization returns, and whether declines are stored
- Fix the doc statement the code contradicts

## Your Turn: Activity 01

- **Orient the Assistant** · Kind: **Explore** · about 32 minutes
- Open this activity's `end` folder for your track and run the tests: `42 passed`
- Record your sign-in, memory setting, model, and mode in `notes/01-orientation.md`
- Ask five questions (two of your own); verify each answer against code and tests
- Kiro: generate the steering, correct it, and add `standards.md`
- Copilot: generate the instructions, correct them, and write the constitution
- Add one rule the code follows that no ADR states
- Fix the source of a wrong answer, then ask that question again in a fresh session
- Finish the **Governance check** in your notes

## Summary

- An agent plans, acts with tools, observes, and repeats; it knows only what it read
- You author the intent, review every draft, and own the result
- Hallucination, non-determinism, and context limits: verify with evidence you opened
- Kiro **Supervised** and Copilot **Manual** all day; Auto model choice is separate
- Instruction files reach every request: generate, correct against the code, commit
- Prompts hold repo content and synthetic data, on your organization's account
