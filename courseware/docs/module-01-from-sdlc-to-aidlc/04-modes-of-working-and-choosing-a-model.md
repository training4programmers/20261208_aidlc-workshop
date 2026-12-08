# Modes of Working and Choosing a Model

## Introduction

Three settings decide what happens when you send a prompt: the **mode** (whether the assistant answers, plans, or acts), the **permission level** (which of its actions wait for your approval), and the **model** (which one runs, and what it costs). Kiro and Copilot both expose all three under different names, and the controls move between releases, so look for the behavior described here if a label differs in your build.

[Demo 01](../../demos/01-orient-the-assistant/) and [Activity 01](../../activities/01-orient-the-assistant/) both start by checking these settings, and the activity records them at the top of the orientation notes. The course keeps Kiro on **Supervised** and Copilot on **Manual** for the whole day.

---

## GitHub Copilot in VS Code

### Ask, Plan, and Agent

A chat runs in a harness, chosen in the **Session Target** picker in the chat input. The course uses **Copilot**, the default; the older **Local** harness is deprecated and is removed in February 2027. The Copilot harness has three built-in agents, picked from the agent picker:

- **Ask** answers questions about the code. It searches and reads the workspace but doesn't edit files, which makes it the safe choice for orientation.
- **Plan** (or `/plan`) researches a change and proposes a step-by-step plan before any code is written. The plan ends on a **Review Plan** card: **Implement Plan** carries it out at your current permission level, **Approve Plan Only** ends planning without implementing, and **Reject** discards it. **Implement with Autopilot** carries the plan out in Autopilot (below), which keeps working without stopping for your review between turns.
- **Agent** edits files and runs terminal commands, looping until it judges the task done. Spec Kit's `/speckit-*` skills run in Agent.

### Permission levels

A separate permissions picker in the chat input sets which actions wait for you:

| Level | What happens |
|---|---|
| **Manual permissions** (the default) | Terminal commands and other tool calls that aren't already approved wait for you, with the full command shown. File edits are written to disk, and you keep or undo each one. |
| **Assisted permissions** | A model reviews each tool call and approves the ones it judges low-risk; you're asked about the rest. |
| **Allow all** | Tool calls run without asking. |

**Autopilot** is a mode, not a permission level, in the Copilot harness: you choose it from the mode picker, and the agent keeps working across turns, without waiting for your next prompt, until it judges the task done. The permission level still decides which actions wait for you; only the deprecated Local harness lists Autopilot as a permission level that approves tool calls.

At Manual permissions, a waiting command is a decision point: allow it once, or refuse it and tell the agent what to do instead. Keeping an edit doesn't stage or commit it. **Restore Checkpoint** returns the session's file edits to an earlier request, but it doesn't reverse terminal commands.

---

## Kiro

### Chat sessions and specs

Kiro's agent works in three ways:

- A **chat session** handles questions and small changes. You add context with `#` references: files and folders, `#Git Diff`, `#Problems`, and `#Terminal`.
- **Plan mode** is a read-only planning agent: it asks questions, reads the code, and proposes a plan that stays in the chat instead of becoming spec files. Once you approve the plan, Kiro starts carrying it out.
- A **spec** structures a larger change into files in `.kiro/specs/<name>/`. A **Feature spec** (started **Requirements-First** or **Design-First**) produces `requirements.md` in EARS notation (WHEN ... THE SYSTEM SHALL ...), then `design.md`, then `tasks.md`, with a review before each next file. A **Bugfix spec** is the same idea for a defect. Tasks run one at a time (**Start task**) or all together (**Run All Tasks**, in parallel waves).

**Quick Spec** writes all three files without the review between them. The course shows Quick Spec and Run All Tasks as counter-examples to the gated method and never uses them in a lab: the labs use a Requirements-First Feature spec and run one task at a time.

### Modes

| Mode | What happens |
|---|---|
| **Supervised** | You review the agent's file changes and accept or reject them. |
| **Accept file changes** (formerly Autopilot) | File changes are accepted as the agent makes them. |
| **Approve for me** | A model approves the actions that no rule settles. |

Where **Approve for me** isn't available, the chat shows an **Autopilot** switch instead; off is the equivalent of Supervised. Command rules live in `permissions.yaml`, where deny beats ask and ask beats allow. In Supervised mode Kiro asks before each action whatever the allow rules say, and a deny rule still blocks; in the other modes an allow rule lets a command run without asking. Kiro keeps those files outside the repository, one for your user (`~/.kiro/settings/permissions.yaml`) and one per workspace under `~/.kiro/workspace-roots/`, so a cloned repository can't bring its own rules. **Checkpoints** let you restore or revert the agent's file changes, but shell commands and MCP changes aren't tracked, so a checkpoint can't undo what a command did.

---

## The Two Tools Side by Side

| | Kiro | GitHub Copilot in VS Code |
|---|---|---|
| Ask about the code | a chat session (Supervised, so any edit waits for you) | **Ask** |
| Plan before code | a Feature spec: requirements, design, tasks; or Plan mode | **Plan**; or Spec Kit's `/speckit-specify`, `/speckit-plan`, `/speckit-tasks` |
| Edit files and run commands | a chat session, or one spec task | **Agent**; or `/speckit-implement` |
| Most supervised setting | **Supervised** (where the chat shows an Autopilot switch instead: off) | **Manual permissions** (the default) |
| More autonomous settings | Accept file changes, Approve for me (or the Autopilot switch, on) | Assisted permissions, Allow all, and the Autopilot mode |
| Command rules | `permissions.yaml`, outside the repository (deny, then ask, then allow) | per-command approval at Manual permissions |
| Undoing agent edits | checkpoints (not shell or MCP changes), then Git | keep or undo each edit, or **Restore Checkpoint** (not terminal commands), then Git |
| Automatic model choice | **Auto** | **Auto** (one model per request) and **Copilot Fusion** (several models for one task) |
| Billing unit | Kiro credits, with a multiplier per model | AI Credits (1 credit = $0.01) |
| Course setting | **Supervised** | **Manual** |

---

## "Auto Mode" Means Two Different Things

"Auto mode" can refer to two unrelated settings: automatic model selection, and the permission modes that let the agent act without you.

**Auto model selection.** Both tools offer **Auto** in the model picker, which routes each request to a model the tool chooses.

- In Copilot, **Auto** picks one enabled model per request, and **Copilot Fusion** can use several enabled models for one task, bills each one it uses, and has effort levels (Standard, High, Max). Depending on the client, the picker shows one or both. Record Fusion and its effort level the way you'd record a model.
- In Kiro, Auto routes between models. An administrator can turn on an approved-model list, and then only the selected models are available, Auto among them only if it's selected. An organization that wants processing to stay on named models approves only those, leaves Auto off the list, and sets a default model.

**Autonomous permission modes.** Copilot's Allow all level, and Kiro's Accept file changes and Approve for me, decide which actions run without you, whichever model runs; Copilot's Autopilot mode decides whether the agent keeps going without waiting for your next prompt.

The two settings are independent: Auto model selection with Manual or Supervised permissions is a common and safe combination, and it's what Activity 01's solution notes record. An autonomous permission mode combined with a loosely scoped prompt removes the points where you'd have noticed a problem.

---

## Choosing a Model for the Task

Model names and prices change often, so the course teaches models by **tier**:

- **Fast** models answer quickly and cheaply and handle clear, pattern-shaped work.
- **Balanced** models are the everyday choice for chat and agent work with a clear brief.
- **Frontier reasoning** models spend more time and tokens reasoning, and are worth it for ambiguity, tradeoffs, and hard debugging.

| Task in this course | Start with | Why |
|---|---|---|
| Orientation questions about the code | balanced, or Auto | it has to read several files and connect them; you check the answers anyway |
| Drafting steering or instruction files | balanced | summarizing structure; you correct the draft |
| Requirements and design from a change request | balanced or frontier reasoning | ambiguity, tradeoffs, and conformance to the ADRs |
| One implementation task with its tests | balanced | the task bounds the scope, and the tests check the result |
| Renames, formatting, boilerplate | fast | the pattern is clear |
| A failing test with an unclear cause | frontier reasoning | competing hypotheses need depth |

Two constraints narrow the choice: you pick only from the models your organization approves ([Chapter 06](06-governance-prompts-permissions-models-and-context.md)), and when you compare two answers to the same question, you keep the model the same so you know whether the prompt or the model made the difference. Record the model you used in your notes and in the pull request template, which asks for the model name or Auto.

---

## What It Costs

Agent work costs more than a single answer, because each step of the agent loop is another model request that resends the growing context: instructions, files read, tool output, and the conversation so far. Cost rises with the model tier, the length of the session, and the size of what the agent reads.

- **Copilot** bills chat and agent work in **AI Credits** (1 credit = $0.01). A Business seat includes 1,900 credits per user per month and an Enterprise seat 3,900, pooled across the organization. On GitHub.com, **Copilot settings** (from your profile picture), under **Usage**, shows what you've used; so does the Copilot icon in the VS Code status bar.
- **Kiro** bills in credits, with a multiplier for each model, so a larger model uses credits faster. Individual plans range from Free through Pro, Pro+, Pro Max, and Power, and organizations buy team or enterprise subscriptions with pooled credits; the Free plan's 50 credits a month are too few for this course. Kiro's usage panel shows what you've used.

Activity 01's solution notes record a few dozen credits in each tool for the whole activity. Habits that keep the number down are the same ones that keep answers accurate: start a fresh session for each new topic, attach the files that matter instead of leaving the agent to search widely, cap the output in the prompt (the course's prompts ask for at most six requirements and five tasks), and run one task at a time so a wrong turn is caught after one step.

---

## Summary

- Copilot's **Ask**, **Plan**, and **Agent** answer, plan, and act; Kiro does the same work in **chat sessions**, **Plan mode**, and **specs**, where Quick Spec and Run All Tasks skip the reviews the course relies on.
- Permission levels are a separate dial: Copilot's **Manual permissions** (default), Assisted permissions, and Allow all, with **Autopilot** as a separate mode; Kiro's **Supervised**, Accept file changes, and Approve for me, with command rules in `permissions.yaml` outside the repository.
- "Auto" means either **Auto model selection** or an **autonomous permission mode**; in Kiro, an organization that wants processing on named models approves only those and leaves Auto off its approved-model list.
- Choose a model by **tier** (fast, balanced, frontier reasoning) from your organization's approved list, and record it (for **Copilot Fusion**, with its effort level).
- Copilot bills **AI Credits** (1 credit = $0.01) and Kiro bills **credits** with per-model multipliers; agent sessions cost more as context grows.
- The course runs Kiro on **Supervised** and Copilot on **Manual** all day.
