# Governance: Approval, Traceability, and Conformance

## Introduction

In a regulated firm a change has to be explainable after it ships: who asked for it, who agreed to what it does and how it does it, what was built, and how it was checked. The spec-driven method produces that evidence as it goes, provided each approval is recorded in a form an auditor can rely on and each artifact cites the one before it.

[Demo 02](../../demos/02-requirements-and-design/) records the requirements and design approvals for CR-311 in both tools. In [Activity 02](../../activities/02-requirements-and-design/) you record two approvals in `notes/02-spec-review.md` and fill in the Governance check at its end.

---

## Approval as a Record

In a team, an approval is a comment on the change-request issue, posted by the approver from their own account, that cites the commit holding the approved artifact:

```markdown
Design approved at commit a72e5b8 (`.kiro/specs/daily-transfer-limit/design.md`).
Reviewed against ADRs 0001 to 0004 and `.kiro/steering/standards.md`; checklist results in
`notes/02-spec-review.md`.
```

For an auditor, the comment's account identifies the approver, its timestamp shows when, and the SHA fixes what was approved, so this command reproduces that version later, whatever has happened to the file since:

```powershell
git show a72e5b8:.kiro/specs/daily-transfer-limit/design.md
```

Markers inside the files don't serve as approvals. The `Status` line at the top of a Spec Kit `spec.md` and the ticked boxes in `checklists/requirements.md` can be written by anyone with write access, including the assistant, and they don't say who reviewed what. Keep them accurate, and treat the approver's comment as the record; the assistant never approves an artifact.

If an approved artifact changes, the old approval no longer covers it. Commit the change and get a new comment citing the new SHA; `git diff a72e5b8 -- .kiro/specs/daily-transfer-limit/design.md` shows the approver what changed.

The lab folders have no issue or commits, so in the activities an **Approved** line in the notes, written before the next stage starts, stands in for the comment.

---

## Segregation of Duties

Different people approve different stages, so no one person both decides what a change does and judges whether it's acceptable:

| Artifact | Approved by | Because they own |
|---|---|---|
| Requirements | The product owner | The business rules and the answers to open questions |
| Design | An architect or the tech lead | Conformance with the architecture and the ADRs |
| Tasks | The tech lead | The plan of work and the size of each step |
| Pull request | A reviewer who isn't the author, after CI passes | The check that the code matches the approved spec |

The engineer who writes the artifacts with the assistant is their author, and an author doesn't approve their own work. In the lab you play every role, so say so in the Governance check of your notes file, as the solution does: "In our team the product owner approves requirements and the tech lead approves the design; here I played both roles."

---

## Traceability

Traceability means each artifact cites the one before it. You can then follow a line of code back to the business rule that required it, and follow a business rule forward to the code and tests that implement it.

![The traceability chain for CR-2048: issue, requirements with IDs, design citing requirements, tasks citing requirements, one commit per task, a pull request linking the change request, spec, and approvals, then CI checks and human review](../../diagrams/png/02-traceability-chain.png)

*Figure: The traceability chain. Each link cites the one before it, and the requirements, design, and tasks each carry an approval comment that cites a commit SHA.*

| Link | How it cites the previous one | CR-2048 example |
|---|---|---|
| Change request | The issue holds the business rules | The CR-2048 issue, rules 1 to 6 |
| Requirements | Each requirement maps to a rule and has an ID | Kiro 2.1 and 2.2; Spec Kit FR-002 |
| Design | Components cite requirement IDs | `within_daily_outbound_limit` (Req 2, 4.2) |
| Tasks | Each task cites the requirements it implements | Kiro task 4: `_Requirements: 2.1, 2.2, 2.3, 3.1, 3.2, 4.1, 4.2, 4.3, 5.1, 6.1_`; Spec Kit T004: `(FR-002 to FR-006)` |
| Commits | One commit per task, naming the change request and the task | `CR-2048 task 4: the daily-limit rule and its tests` |
| Pull request | Links the change request, the spec files, and the approval comments | `Closes #<number> (CR-2048)`; "approved at `3f9c2d1`" with a link to the comment |
| CI and review | Run on the pull request before it merges | Ruff, the tests, the dependency check, and an approving review |

With the chain in place, an auditor's two usual questions have short answers. Why a piece of code exists: from the commit to its task, the task's requirements, and the rule in the change request. Where rule 2 is enforced and tested: the same chain in the other direction. A link that cites nothing is a gap: a task that cites no requirement is work nobody approved, and a requirement that no task cites is approved behavior nobody built. Spec Kit's `/speckit-analyze` checks the spec, plan, and tasks for gaps like these (Module 3).

---

## Conformance With Existing Architecture and Standards

A change has to follow the decisions the service has already made. For the Payments service those are the four ADRs in `docs/adr/` (money in integer minor units, problem details for errors, audit every state change, the injected UTC clock) and the dependency policy, which requires an architecture review board reference in `dependency-policy.toml` for every direct dependency. Conformance is checked in layers:

| Layer | Kiro | Spec Kit | Catches |
|---|---|---|---|
| The assistant's context | `.kiro/steering/standards.md`, included always, with `#[[file:…]]` to each ADR | The constitution, whose principles cite the ADRs | Many nonconforming proposals before they're written |
| The design gate | The design's conformance section, checked by the approver | The plan's Constitution Check, checked by the approver | Wrong patterns, new tables, new dependencies |
| Automated checks | `tests/test_conventions.py`, `scripts/check_dependencies.py`, and Ruff in CI | The same | Float amounts, `datetime.now()` outside `clock.py`, unapproved dependencies |
| The pull request review | The template's checklist: matches the spec, follows `docs/adr/`, no new dependency | The same | What the other layers missed |

The automated checks cover only what can be checked mechanically. Whether the new rule sits before `sufficient_funds`, or whether a design should have reused the existing rejection path, is a judgment the approver makes at the design gate.

---

## When a Spec Conflicts With a Standard

Sometimes the assistant proposes something a standard forbids, or a requirement seems to need it. Don't work around the standard in code, and don't approve the artifact with a note to fix it later. The context files from Module 1 say the same: `standards.md` tells Kiro that a requirement, design, or task that conflicts with an ADR is wrong and to say so, and the constitution states that where it and an ADR disagree, the ADR wins.

Decide which side is wrong:

1. **The design is wrong.** This is the usual case: `datetime.now()` in a rule, or a new table where a query would do. Fix the design; the requirement stands.
2. **The requirement is wrong**, because it asks for behavior the standards rule out, such as not auditing rejected payments to reduce the volume of events (ADR 0003 requires them). Take it back to the product owner with the architect; the requirement changes and gets a new approval.
3. **The standard is out of date.** Change it through its own reviewed change, usually a new ADR that supersedes the old one, approved by the architect, then update the constitution or steering to match. The feature continues after that change merges, and the feature's own pull request doesn't change the standard.

Record the outcome where the next reviewer will find it. In Spec Kit, that's `research.md` as a decision with its alternatives, or the plan's Complexity Tracking table when the approver accepts a justified exception to a principle. In Kiro, it's the design's conformance section. Mention it in the approval comment as well.

---

## Summary

- In a team, an approval is a comment on the change-request issue by the approver, citing the artifact's commit SHA, so it records who approved, when, and which version; in the labs, an **Approved** line in the notes stands in for it.
- Status lines and ticked checklist boxes in the files aren't approvals, and an artifact changed after approval needs a new approval.
- The product owner approves requirements, an architect or tech lead approves the design, and authors don't approve their own work; in the lab you play each role and say so in your notes.
- Traceability runs from the change request through requirement IDs, design components, and tasks to one commit per task, the pull request, and its checks.
- Conformance is checked in layers: the assistant's context, the design gate, automated checks, and the pull request review.
- When a spec conflicts with a standard, fix the design, take the requirement back to its owner, or change the standard through its own reviewed change, and record the decision.
