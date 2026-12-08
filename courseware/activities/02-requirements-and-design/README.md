# Activity 02: Requirements and Design

## Objective

Take change request ([CR](#glossary)) CR-2048 through requirements and design. At each stage you write the prompt, work out what the
draft must contain before you read it, review it, and record the approval in your notes before the
next stage starts.

## Prerequisites

- Activity 01's setup: your tool signed in, Supervised mode (Kiro) or Manual permissions (Copilot).
- Reading: Module 02's [The Four Stages and Their Approval Gates](../../docs/module-02-spec-driven-development/02-the-four-stages-and-approval-gates.md)
  and [Reviewing Requirements and Design](../../docs/module-02-spec-driven-development/05-reviewing-requirements-and-design.md).

## Skills Practiced

- Writing a stage prompt from its parts, and deciding what the draft must contain before you read it
- Reviewing requirements and a design against checklists, the architecture decision records ([ADRs](#glossary)), and the code
- Getting the product owner's answer and recording each approval before the next stage

## The change request

You paste this below your first prompt in Task 1:

```markdown
## CR-2048: Daily outbound transfer limit

**Requested by:** Payments Product (product owner)
**Driver:** Fraud operations, RISK-0417: losses from compromised accounts drained by many payments in one day

Today a customer can send any number of payments, each up to their tier's per-payment maximum. Fraud operations needs a cap on how much can leave an account in one day.

### Business rules

1. Each account tier has a daily outbound limit, in the account's currency: standard 5,000.00, premium 25,000.00, business 100,000.00. Operations must be able to change the values without a code change.
2. A payment is rejected when it would take the account's completed outbound payments for the day over the limit. A payment that reaches the limit exactly is allowed.
3. Rejected payments don't count toward the limit, and neither do payments the account receives.
4. A rejection tells the caller how much of the day's limit remains, and is stored and audited like every other rejection.
5. Retrying a payment that already succeeded (same idempotency key and body) still returns the original result, even after the account has reached its limit.
6. When a payment breaks more than one rule, the existing order applies; the daily limit is reported before insufficient funds.

### Out of scope

Per-customer limits, notifications, concurrent submissions, and totals across currencies.

### Open question for the product owner

What counts as "a day"?
```

## The product owner's answer

Your spec should raise the open question in CR-2048. Open this only when it does.

<details>
<summary>What counts as "a day"?</summary>

A day is the **Coordinated Universal Time ([UTC](#glossary)) calendar day**, 00:00:00 to 23:59:59 UTC: the same boundary the ledger uses for
end-of-day reconciliation. Where a tool asks for a short answer, reply:

```text
UTC calendar day
```

</details>

## The review checklists

Record the results in `notes/02-spec-review.md`.

**Requirements**

1. Every business rule in CR-2048 maps to at least one requirement.
2. Each requirement is testable: one condition, one observable outcome.
3. Boundaries are explicit: equal to the limit, the start of a new day.
4. Nothing outside the change request's scope.
5. Open questions are answered by the product owner, not assumed.
6. Terms are defined once and used the same way throughout.

**Design**

1. Every requirement is covered by a component or step.
2. It follows the existing rule pattern (`PaymentContext`, `DEFAULT_RULES`, `REJECTION_TITLES`).
3. Time comes from the injected clock, in UTC (ADR 0004).
4. No new endpoint, table, or dependency unless a requirement needs one.
5. Errors use the existing problem path (ADR 0002) and rejections are audited (ADR 0003).
6. The testing strategy names where each requirement is tested, without a new dependency.

## Recording an approval

When an artifact passes all six checks, add a line under its checklist in `notes/02-spec-review.md`
before you start the next stage:

```markdown
**Approved:** requirements, as the product owner, after all six checks passed.
```

In your team, the product owner approves requirements and a tech lead approves the design, each in a
comment on the change request that cites the commit; here you play both roles.

## Choose your track

| Track | Instructions | One good answer |
|---|---|---|
| Kiro | [README-kiro.md](README-kiro.md) | [kiro/solution/](kiro/solution/) |
| GitHub Copilot + Spec Kit | [README-copilot.md](README-copilot.md) | [copilot/solution/](copilot/solution/) |

## Requirements

- [ ] Your notes hold the boundary cases and the two rejection codes, each written before its draft.
- [ ] Requirements: at most six, with the product owner's answer to the day question.
- [ ] A design that passes all six design checks, with the evidence in your notes.
- [ ] Two **Approved** lines, each written before the next stage started.
- [ ] `notes/02-spec-review.md` records both checklists and ends with a **Governance check**.

## Reference

- Concepts: [Module 02: Spec-Driven Development](../../docs/module-02-spec-driven-development/)
  (especially [Specs in Kiro](../../docs/module-02-spec-driven-development/03-specs-in-kiro.md),
  [Specs with Spec Kit](../../docs/module-02-spec-driven-development/04-specs-with-spec-kit.md), and
  [Governance](../../docs/module-02-spec-driven-development/06-governance-approval-traceability-and-conformance.md))
- Worked example: [Demo 02](../../demos/02-requirements-and-design/)
- Slides: [Requirements and Design](../../slides/md/02-Requirements-and-Design-Slides.md)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **UTC** (Coordinated Universal Time): the world's reference time, with no time-zone offset and no daylight saving time.
