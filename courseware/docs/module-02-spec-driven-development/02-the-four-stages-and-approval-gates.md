# The Four Stages and Their Approval Gates

## Introduction

The method in this course takes one change request through four stages: **requirements**, **design**, **tasks**, and **implementation**. Each stage produces an artifact in the repository, and a person approves that artifact before the next stage starts. Kiro and Spec Kit name the files differently ([Specs in Kiro](03-specs-in-kiro.md), [Specs with Spec Kit and GitHub Copilot](04-specs-with-spec-kit.md)), but the stages and the gates are the same in both.

[Demo 02](../../demos/02-requirements-and-design/) and [Activity 02](../../activities/02-requirements-and-design/) cover the first two stages and their gates, on CR-311 and CR-2048. Module 3 covers tasks and implementation.

![A change request flows through requirements, design, tasks, and implementation to a pull request, with an approval gate after each of the first three stages](../../diagrams/png/02-four-stages-and-gates.png)

*Figure: The four stages. At each gate a human reviews, edits, commits, and records the approval; implementation runs one task at a time, each reviewed, and ends in a pull request.*

---

## The Stages and Their Artifacts

Each stage answers one question, and the gate after it checks the answer:

| Stage | Question | Kiro | Spec Kit | The approver checks |
|---|---|---|---|---|
| Requirements | What must the change do? | `requirements.md` | `spec.md` | Every rule in the change request is covered; each requirement is testable; boundaries are explicit; nothing out of scope; open questions answered by their owner |
| Design | How does it fit the service? | `design.md` | `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md` | Every requirement is covered; existing patterns and ADRs are followed; no new table, endpoint, or dependency without need; tests planned for each requirement |
| Tasks | In what steps is it built? | `tasks.md` | `tasks.md` | Each task is small, includes its tests, and cites the requirements it implements; together they cover every requirement |
| Implementation | Does each step do what its task says? | One commit per task | One commit per task | Each diff matches its task and nothing else; the tests pass |

**Requirements** describe behavior a caller or user can observe, in the language of the change request, and leave the mechanism to the design. **Design** maps that behavior onto the existing code: which modules change, what data is read or stored, how errors and audit events are produced, and where each requirement is tested. **Tasks** cut the design into steps small enough to review as one diff each, with each step's tests inside it. **Implementation** runs one task at a time; each task's diff is reviewed and committed before the next starts, and the last step is a pull request that links the change request, the spec, and the approvals.

---

## What "Approve" Means

Approval is four actions, taken in order, by the person who owns the stage:

1. **Review** the artifact against the stage's checklist. [Reviewing Requirements and Design](05-reviewing-requirements-and-design.md) has the checklists for the first two gates.
2. **Edit** it until it passes. Fix small things yourself, and ask the assistant for targeted revisions of larger ones ("rewrite 2.1 as two criteria"). Read every revision.
3. **Commit** the artifact on its own, so one commit holds the approved version and nothing else, and push it.
4. **Record** the approval as a comment on the change-request issue, posted by the approver, citing the commit SHA.

In a team, for the CR-2048 requirements in Kiro, steps 3 and 4 look like this:

```powershell
git add .kiro/specs/daily-transfer-limit/
git commit -m "CR-2048: requirements"
git push -u origin cr-2048-daily-limit
git log -1 --format=%h
# 3f9c2d1
```

Then, on the change request's issue on GitHub.com:

```markdown
Requirements approved at commit 3f9c2d1 (`.kiro/specs/daily-transfer-limit/requirements.md`).
Every CR-2048 rule maps to a requirement, and the open question is answered in the glossary.
Review notes: `notes/02-spec-review.md`.
```

Push before you comment, so the SHA in the comment links to a commit GitHub can show. The SHA matters because the file keeps changing after approval: later stages edit it, and the assistant can rewrite it in any session, so "approved" has to name a version. This command shows anything that changed in the file since the approval:

```powershell
git diff 3f9c2d1 -- .kiro/specs/daily-transfer-limit/requirements.md
```

If an approved artifact has to change, because a later stage found a problem in it, edit it, commit and push, and get a new approval comment that cites the new SHA. [Governance: Approval, Traceability, and Conformance](06-governance-approval-traceability-and-conformance.md) covers who posts each approval and why the record is a comment.

The lab folders are local and nothing is committed, so in the labs steps 3 and 4 become one line in the activity's notes, written before the next stage starts:

```markdown
**Approved:** requirements, as the product owner, after all six checks passed.
```

---

## Why the Gates Exist

Each stage is cheaper to correct than the one after it. Take the open question in CR-2048, what counts as "a day", and suppose the answer is wrong:

| Found at | What correcting it costs |
|---|---|
| Requirements | One glossary definition and the criteria that use it |
| Design | The above, plus the time-window calculation and the testing strategy |
| Tasks | The above, plus the tasks that compute the window and test the boundary |
| Implementation | The above, plus the code, the boundary tests, the docs, and another round of review |
| After release | A defect in a fraud control: payments wrongly blocked or wrongly allowed, an incident, and possibly a regulatory finding |

Gates also stop errors from compounding. Each stage's output is the next stage's input, so an unreviewed mistake in the requirements becomes a design built on it, tasks that implement it, and tests that confirm it, because a test written from a wrong requirement passes against the wrong code.

The reviews also stay small: a page of requirements takes minutes to check line by line, while the same decisions spread through a few hundred lines of diff take much longer to find, and some of them won't be found. Keep the review small on purpose by capping the output in the prompt, because a long first draft hides problems and invites skimming: at most six requirements, a one-page design, and at most five tasks with the tests inside each task.

---

## The Counter-Examples

Both tools can run without the gates, and the course shows those modes only as counter-examples:

- Kiro's **Quick Spec** writes requirements, design, and tasks in one pass with no approval between them.
- Kiro's **Run All Tasks** runs every task in the spec, in parallel waves, instead of one task at a time with a review after each.
- In Spec Kit, nothing stops you running `/speckit-specify`, `/speckit-plan`, `/speckit-tasks`, and `/speckit-implement` back to back, and `/speckit-implement` works through every task in `tasks.md` unless you scope it to one.

Each produces the same files as the gated method, but without the reviews and approval records that make those files evidence. In the labs, every stage stops at its gate.

---

## Summary

- The four stages are requirements, design, tasks, and implementation; each produces an artifact in the repository that the next stage builds on.
- To approve, the stage owner reviews the artifact, edits it, commits it alone, pushes, and comments on the change-request issue citing the commit SHA; in the labs, an **Approved** line in the notes stands in for the commit and the comment.
- The SHA pins the approved version; a change after approval needs a new commit and a new approval.
- Each stage is cheaper to correct than the next, and an unreviewed error is built on by every later stage.
- Cap the output (six requirements, a one-page design, five tasks) so each review fits the time you have.
- Quick Spec, Run All Tasks, and an unscoped `/speckit-implement` skip the gates and appear only as counter-examples.
