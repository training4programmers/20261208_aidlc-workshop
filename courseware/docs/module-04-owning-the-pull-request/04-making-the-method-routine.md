# Making the Method Routine

## Introduction

On your own team, not every change justifies an approval at every stage. The approvals and disclosures mean something only when the team agrees on them, and a baseline taken before you start shows after a few weeks whether the method is helping.

In [Demo 04](../../demos/04-own-the-pull-request/) the instructor finishes the card-freeze change with its pull request description, and the last task of [Activity 04](../../activities/04-own-the-pull-request/) asks you to write `notes/04-personal-plan.md`: where you'll apply the method in your own work over the next four weeks, and how you'll know it's working.

---

## Pick Where to Apply It

The method costs review time at every gate, so start where that time buys the most.

**Small tickets first.** A change with one clear rule and a few files lets you run the whole loop in a day and learn the mechanics where the review is easy: a short requirements file, a design that fits on a page, two or three tasks. Adding a reason code to a failure log, or pagination to one endpoint, is the right size.

**Design-heavy changes for the requirements and design stages.** When your team keeps finding problems in review that a design discussion would have caught, run the requirements and design stages, get the design approved by the tech lead or architect, and decide afterwards whether to continue with tasks in the assistant. The reviewed design is worth having even if you implement it another way.

**Bug fixes.** A bug has a current behavior, an expected behavior, and behavior that must not change. Writing those down and starting with a failing test keeps the fix to the defect. In Kiro, a Bugfix spec has that shape; on the Copilot track, `/speckit-specify` can describe the current and expected behavior before any code.

Match the depth to the change:

| Change | Stages | Approvals |
|---|---|---|
| A typo, a version bump, a config value | None; a normal pull request | The usual review |
| A small ticket | Short requirements, tasks, implementation | Product owner on the requirements |
| A design-heavy change | Requirements and design first, then tasks | Product owner on the requirements; architect or lead on the design |
| A bug | Current, expected, and unchanged behavior; a failing test first | The usual review, plus whoever owns the behavior |

---

## Team Agreements

One developer can follow the method alone, but its records only mean something when the team agrees on them.

- **Context files are reviewed like code.** Kiro steering files, `.github/copilot-instructions.md`, the Spec Kit constitution, and `AGENTS.md` change what every later session does. They go through pull requests with a named reviewer, the same as `src/`.
- **Approvals are recorded on the ticket.** The approver comments on the change request issue, citing the commit SHA of the artifact they approved. Segregation of duties applies: the product owner approves requirements, an architect or lead approves the design, and the author doesn't approve their own stage.
- **Pull requests disclose AI assistance.** The description's AI-assistance section names the tool and its permission mode, the model or Auto, and what the assistant generated, and the author ticks "I have read every changed line" only when it's true.
- **One task per commit.** Each commit implements one approved task with its tests, so a reviewer can walk the commits in order and a revert removes one task.
- **Defaults stay conservative.** Kiro runs in Supervised mode and Copilot with Manual permissions, on the models the organization approved. An organization that wants processing to stay on named models approves only those in Kiro and leaves Auto off the approved list, and GitHub's Copilot approvals stay off, so a person approves every merge.

---

## Keep the Context Current

Steering files, instructions, and the constitution describe the codebase as it was when someone last edited them. A context file that describes an old layout steers the assistant toward it, and an AI review checks the code against that layout without flagging that it's out of date.

- **Update context in the same pull request as the change that makes it stale.** A new ADR, a renamed package, or a new convention changes the context files in the same diff, and the reviewer checks both.
- **Point at sources instead of copying them.** A Kiro steering file can include an ADR with `#[[file:docs/adr/0004-injected-utc-clock.md]]`, and each constitution principle in Activity 01's Copilot solution that summarizes an ADR names it, so a reader can check the rule against its source when either changes.
- **Add a rule after a repeated mistake, and delete one that no longer holds.** When the assistant makes the same correction necessary twice (reaching for `datetime.now()`, say), write the rule down. When a rule stops being true, remove it.
- **Review the files on a schedule.** A retrospective every few weeks is enough: read each file against the code and correct what's wrong.

On the Copilot track, `/speckit-constitution` amends the constitution; in Kiro, edit the steering files in the editor and commit them like any other change.

---

## Signals That It's Working

Take a baseline before you start, so the comparison is with your team's own numbers. Counting the review rounds on your last ten merged pull requests on GitHub.com takes a few minutes.

- **Fewer review rounds per pull request**, because the reviewer's questions were settled at the requirements and design gates.
- **Pull requests that link their spec and their approval comments**, so a reviewer or an auditor can follow the chain from the change request to the merge.
- **Authors who can explain every line** without opening the chat history, and reviewers who ask them to.
- **Fewer defects traced to a misunderstood requirement**, which shows up in bug reports over months rather than weeks.

---

## Anti-Patterns

- **Quick Spec or Run All Tasks for everything.** Quick Spec writes requirements, design, and tasks without approval gates, and Run All Tasks implements every task in one pass, so the result is one large diff that nobody approved stage by stage. The Copilot track's equivalents are running `/speckit-implement` over all tasks at once and raising the permission level to Allow all, or switching to the Autopilot mode, to go faster.
- **Approving without reading.** An approval comment that cites a SHA nobody read turns the gate into a formality, and the audit trail then records a review that didn't happen.
- **Gold-plated specs for trivial changes.** Six requirements for a one-line fix cost more review than the change deserves, and teams that pay that cost a few times stop using the method where it would help.
- **Pasting the assistant's summary as the pull request description.** The summary describes what the assistant intended; the description should describe what the diff does, in the author's words.
- **Context files nobody owns.** Without an owner and a review date, they go stale, and every session inherits the errors.

---

## A Personal Four-Week Plan

Activity 04's last task fills in this template in `notes/04-personal-plan.md`:

```markdown
# Activity 04: My plan for the next four weeks

## Where I'll use the method

| Week | Work item | Stages I'll run with <your tool> | Why this one |
|---|---|---|---|
| 1 | <a small ticket> | <the whole loop> | <small enough to finish in a day> |
| 2 | <a design-heavy change your team owns> | <requirements and design only> | <where review keeps surprising you> |
| 3 | <a bug from your queue> | <current, expected, unchanged behavior; failing test first> | <to try the method on a defect> |
| 4 | Retrospective with the team | n/a | <what to decide together> |

## Before I start

- <the context files you'll write or review, and who reviews them>
- <what to confirm with your admin: approved models, Auto, code review>
- <how the product owner will record approvals>

## How I'll know it's working

- <a baseline and the change you expect>

## Habits I'm keeping

- <permission mode, task size, commits, your own review before anyone else's>

## Governance check

- <who approves each stage on your team>
- <your organization's rules on models, data, and review that apply>
```

Choose real work items from your backlog, not hypothetical ones. For week 2, pick the kind of change where your team's reviews keep finding design problems. Under *Before I start*, name what you need from other people: the Kiro solution asks the admin which models are approved and whether Auto is on the list, and the Copilot solution checks which models the organization's policy enables and whether code review is on for the team's repos. Under *How I'll know it's working*, both solutions start from a baseline ("we average three review rounds") and add the two signals that need no tooling: every pull request links its spec and approvals, and the author can explain every line without the chat history.

---

## Summary

- Start with small tickets to learn the full loop, use the requirements and design stages on design-heavy changes, and describe current, expected, and unchanged behavior for bug fixes.
- Team agreements give the records meaning: context files reviewed like code, approvals recorded on the ticket with a SHA, AI disclosure on every pull request, and one task per commit.
- Keep steering, instructions, and the constitution current by updating them with the change that makes them stale and reviewing them on a schedule.
- Measure against a baseline: fewer review rounds, pull requests that link specs and approvals, and authors who can explain every line.
- Avoid Quick Spec and Run All Tasks as defaults, approvals nobody read, and heavy specs for trivial changes; write a four-week plan that names real work items.
