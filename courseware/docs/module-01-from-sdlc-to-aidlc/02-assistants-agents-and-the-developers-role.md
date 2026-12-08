# Assistants, Agents, and the Developer's Role

## Introduction

A tool that suggests the next line and a tool that edits five files, runs the tests, and reports back run on the same kind of model; the second also takes actions you have to approve and review.

In [Demo 01](../../demos/01-orient-the-assistant/) and [Activity 01](../../activities/01-orient-the-assistant/) the agent reads the codebase, answers questions about it, and drafts context files, while you decide what's true and what gets committed.

---

## Assistant and Agent

An **assistant** responds to you: it completes code as you type, answers a question in chat, or drafts a function you described, and you decide what to apply.

An **agent** works toward a goal: it uses tools (searching the repository, reading files, editing them, running terminal commands) and keeps going until it judges the goal met or needs you. The pattern it follows is called the **agent loop**:

1. **Plan:** decide the next step from the goal and what it has seen so far.
2. **Act:** call a tool, such as a search, a file read, an edit, or `.venv\Scripts\python -m pytest`.
3. **Observe:** the tool's result is added to the agent's context.
4. **Repeat:** until it reports that it's done, reaches a limit, or stops to ask you.

A short trail from an orientation question on the Payments service shows the loop:

```text
Goal:     Explain how POST /payments decides whether to accept a payment.

Plan:     find the route for /payments
Act:      search the repo for "/payments"; read src/payments/api/payments.py
Observe:  the router validates the body and calls PaymentService.submit
Plan:     read the service and the rules it calls
Act:      read src/payments/services/payment_service.py and payment_rules.py
Observe:  submit builds a PaymentContext and calls first_violation over DEFAULT_RULES
Answer:   a step-by-step description that cites the three files it read
```

The loop has three consequences:

- **The agent knows only what it read.** Its answer about a file it never opened is a guess, however fluent. [Chapter 03](03-failure-modes.md) covers how that goes wrong.
- **Every step is another model request** over a growing context, so an agent session costs more than a single chat answer ([Chapter 04](04-modes-of-working-and-choosing-a-model.md)).
- **Actions have effects.** Edits change files and commands change state, so each tool has permission settings that decide which actions wait for you ([Chapter 04](04-modes-of-working-and-choosing-a-model.md) and [Chapter 06](06-governance-prompts-permissions-models-and-context.md)).

### In the two tools

- **Kiro** is an agentic IDE: both a chat session and a spec run the agent loop. A spec adds structure around it, producing requirements, a design, and tasks as separate files with a review between each.
- **GitHub Copilot in VS Code** offers three built-in agents in the Chat view: **Ask** answers questions about the code without editing it, **Plan** researches a change and proposes a plan, and **Agent** edits files and runs commands. Spec Kit's `/speckit-*` skills run inside Agent and give it the same requirements, design, and tasks structure that Kiro's specs provide.

---

## What Changes in the Developer's Role

When an agent drafts most of the artifacts, the developer's work moves to three responsibilities.

### Author of intent

You state what should be true: the change request, the answers to its open questions, the constraints a design must meet, and the prompt that scopes each step. A model fills every gap you leave with the most plausible guess, so an unresolved ambiguity becomes a decision the model made for you. CR-2048 ends with an open question for the product owner (`What counts as "a day"?`); if nobody answers it, the assistant picks an answer and builds on it.

### Reviewer

Everything the agent produces is a draft: a steering file, a requirement, a design, a task list, code, a test, a pull request description. Reviewing a draft means checking each statement in it against evidence: the code, the tests, the ADRs, and the change request. The approval gates in this course exist to make that review happen at each stage, while a correction is still cheap.

### Accountable owner

Your name is on the commit and the pull request. The pull request template in both lab apps asks you to name the tool and model, list what the assistant generated, and tick a box that says *I have read every changed line and can explain it*. Approval also stays with people: in a regulated organization the product owner approves requirements, an architect or lead approves the design, and a reviewer approves the pull request, so no single person (and no agent) both writes and approves a change. In the lab you play each of those roles yourself.

The SDLC's controls stay in place: changes still go through Git, pull requests, CI, and human review, and the people who approved work before the assistant arrived still approve it.

---

## From AI-Augmented to AI-Driven Delivery

Teams adopt AI coding tools in stages, and the stages differ in who drafts the work and where the human review happens.

![A left-to-right spectrum with three points: AI-assisted (suggestions, you type), AI-augmented (chat and agents do steps you direct), and AI-driven (agents draft each stage from a spec; humans approve between stages), with a note that accountability stays with the developer at every point](../../diagrams/png/01-ai-augmented-to-ai-driven.png)

*Figure: From AI-assisted to AI-driven delivery: the agent drafts more at each step to the right, the human review moves from each suggestion to each stage's artifact, and accountability stays with the developer throughout.*

| | AI-assisted | AI-augmented | AI-driven |
|---|---|---|---|
| Who drafts | you, with suggestions | the agent, one step at a time as you direct it | the agent, each stage from a written spec |
| Where intent lives | in your head and your code | in each prompt | in committed artifacts: requirements, design, tasks |
| What you review | each suggestion as you accept it | each diff | each stage's artifact at a gate, then the pull request |
| Typical risk | accepting a plausible line without reading it | a prompt that leaves out a constraint | an unreviewed artifact that later stages build on |

Moving to the right makes a specification the main input instead of your keystrokes, so requirements and design are reviewed before code exists, when fixing a wrong assumption means editing one sentence instead of redesigning the code built on it.

Most teams work at more than one point. A rename can stay AI-assisted, an exploratory spike AI-augmented, and a change to a regulated payment flow AI-driven with gates. This course practices the right-hand end, because that's where the method and the governance matter most.

---

## Where the Term Comes From: AWS AI-DLC

The name **AI-Driven Development Lifecycle (AI-DLC)** comes from AWS, which published it as a method organized in three phases: **Inception**, **Construction**, and **Operations**. Its material introduces its own vocabulary, including **mob elaboration** (the team working through the AI's proposals together) and **bolts** (short build cycles). AWS also publishes an open-source implementation, `awslabs/aidlc-workflows`, which has grown to five phases.

This course borrows the term and the principle that the AI proposes while people validate before work moves on. It applies that principle to a narrower slice of the lifecycle: one change request in an existing codebase, taken through four stages in the tool you already have, with a recorded human approval between each.

| Stage | Kiro artifact | Copilot + Spec Kit artifact | Approved by (in a real team) | Module |
|---|---|---|---|---|
| Requirements | `requirements.md` | `spec.md` | the product owner | 2 |
| Design | `design.md` | `plan.md` and `data-model.md` | an architect or tech lead | 2 |
| Tasks | `tasks.md` | `tasks.md` | a tech lead | 3 |
| Implementation | code and tests, then a pull request | code and tests, then a pull request | a reviewer, on the pull request | 3 and 4 |

Orienting the assistant (this module) comes before the first stage, because the agent drafts every later artifact from the context it has, and a wrong statement in a context file can carry into each of them. In a team the approval record is the same in either tool: the approver reviews and edits the artifact, commits and pushes it, and comments on the change-request issue that it's approved at a given commit SHA. In the labs you record each approval as a line in that activity's notes.

No lab uses AWS's workflows. If your organization adopts them, the habits from this course carry over: a reviewed artifact at each stage, a named approver, and evidence for every claim.

---

## Summary

- An **assistant** responds and you apply; an **agent** runs a loop of plan, act with tools, observe, and repeat, so its answers depend on what it read and its actions need permission settings.
- Kiro runs the loop in chat sessions and specs; Copilot runs it in Ask, Plan, and Agent, with Spec Kit's skills adding the spec structure inside Agent.
- The developer becomes the **author of intent**, the **reviewer** of every draft, and the **accountable owner** who can explain every changed line.
- Delivery moves from **AI-assisted** to **AI-augmented** to **AI-driven** as the agent drafts more; review moves from each suggestion to each stage's artifact, and accountability stays with the developer throughout.
- **AWS AI-DLC** (Inception, Construction, Operations) is the origin of the term; this course applies its idea to four gated stages for one change request, each approved by a named person and recorded (on the issue in a team, in the notes in the labs).
