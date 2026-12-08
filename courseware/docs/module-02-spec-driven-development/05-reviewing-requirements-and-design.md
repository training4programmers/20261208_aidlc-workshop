# Reviewing Requirements and Design

## Introduction

The first two gates depend on a review that finds problems before they're built on.

[Demo 02](../../demos/02-requirements-and-design/) reviews the card-freeze spec in both tools. In [Activity 02](../../activities/02-requirements-and-design/) you apply the two checklists to your CR-2048 spec and record the results in `notes/02-spec-review.md`.

---

## What a Good Requirement Looks Like

A requirement is good when a tester could write a test for it without asking anyone a question. In practice that means:

- **One condition, one observable outcome.** The test sets up the condition and asserts the outcome: a status code, a stored record, an audit event.
- **Explicit boundaries.** What happens exactly at each limit or cut-off, just past it, and when a new period starts.
- **Defined terms.** Each domain word ("outbound", "completed", "day") is defined once and used with that meaning everywhere.
- **Nothing out of scope.** Every requirement traces to a rule in the change request. Anything else is removed, or raised with the product owner as a separate change request.
- **Open questions answered, not assumed.** The product owner answers each one, and the spec records the answer and its source.

A card-freeze draft can fail the first test with a criterion such as "THE Cards_Service SHALL handle invalid states appropriately". "Appropriately" names no outcome, so no test can fail against it. The review asks for one criterion per outcome, each refusal from CR-311 rule 4 with its own code:

```markdown
4.1 IF an Agent freezes a closed card, THEN THE Cards_Service SHALL respond with 409 `card_closed`.
4.2 IF an Agent freezes a Frozen_Card, THEN THE Cards_Service SHALL respond with 409
    `card_already_frozen`.
4.3 IF an Agent unfreezes a card that isn't frozen, THEN THE Cards_Service SHALL respond with 409
    `card_not_frozen`.
```

A draft can also add a requirement to notify the customer when a card is frozen. CR-311 lists notifications under Out of scope, so the review removes it. A requirement that's reasonable but unrequested is still scope the product owner didn't approve, and it would carry through to design, tasks, code, and tests.

Boundaries are easier to check when you list them before you read the draft. Take each business rule and write down the inputs at its edge and just past it, with the result a test would assert; then find the criterion that decides each one. A case no criterion decides is a missing boundary.

---

## Clarifications: What Is a Day?

CR-2048 ends with an open question for the product owner: what counts as "a day"? Each plausible answer produces different behavior:

| Answer | Behavior |
|---|---|
| The calendar day in UTC | The total resets at 00:00 UTC, which falls at a different local time for customers in different time zones |
| The calendar day in the account's time zone | The total resets at local midnight; the service would need a time zone for each account, which it doesn't store today |
| A rolling 24 hours | There's no reset; each payment counts until 24 hours after it was sent |

The choice affects fraud exposure, the customer's experience, and reconciliation, so it's a business decision that belongs to the product owner. The assistant must not pick one, for three reasons:

- A guessed answer in a requirements document reads the same as a decided one. The design, tasks, and tests then build on it, and nobody may notice it was never decided.
- Both tools are inclined to fill gaps. `/speckit-specify` is instructed to make informed guesses and list them under Assumptions, `/speckit-clarify` offers a recommended answer you can accept with one word, and a Kiro draft can define the term in its glossary without flagging that the definition was a choice.
- In a regulated firm the record has to show who made each decision, and the assistant can't be that person.

So the prompt tells the assistant to list the question rather than answer it, you take the question to the product owner (in the activity, the README gives the product owner's answer), and you record the answer with its source:

- **Kiro:** in the glossary definition of the term and in each criterion that depends on it, noting that the product owner gave the answer.
- **Spec Kit:** through `/speckit-clarify`, typing the owner's answer, which records it under `## Clarifications` and updates the affected requirements and scenarios.

Then check that the answer reached every place that depends on it: the boundary criterion, the edge cases, and a scenario that crosses midnight.

---

## Reviewing the Design Against the Existing Architecture

A design review asks whether the change fits the service as it is. For the Payments service the reference is `docs/ARCHITECTURE.md` and the four ADRs in `docs/adr/`, which the context files from Module 1 point at. Check these in every design for this service:

- **The injected clock (ADR 0004).** Every time value comes from the injected `Clock`, and every datetime is timezone-aware UTC. A `datetime.now()` or `date.today()` call anywhere outside `clock.py` is a finding, even when it asks for UTC: a test can't move `FrozenClock` across a boundary to prove the behavior, and `tests/test_conventions.py` fails on the call.
- **The rule pattern.** A new rule is a function over `PaymentContext` in `DEFAULT_RULES`, with its title in `REJECTION_TITLES`. Rules don't query the database, so whatever a rule needs is loaded into the context before the rules run. The rule's position in `DEFAULT_RULES` decides which rejection a caller sees when a payment breaks more than one rule, so check it against what the change request says about order.
- **Problem details (ADR 0002).** The rejection goes through the existing 422 path, with no new error handling in the router.
- **Audit in the same transaction (ADR 0003).** The existing `payment.rejected` event records the new rejection; an audit step outside the transaction is a finding.
- **No new tables or dependencies without need.** A new table for a value the service can compute from data it already keeps is one more value to keep consistent. A new dependency needs an architecture review approval in `dependency-policy.toml`, so a property-testing library in the testing strategy is a finding; `pytest.mark.parametrize` covers the same cases.

For each check, find the line of the design that meets it and the ADR or code that confirms the line. A check with no such line is a finding, even if the design never contradicts it.

A good design records decisions like these with the alternatives it rejected, so a later reviewer can see why. A decision record for the card freeze, in the form Spec Kit's `research.md` uses:

```markdown
## Decision 1: Where the freeze is stored

- **Decision**: a `frozen` card status and a nullable `frozen_reason` column on `cards`.
- **Alternatives considered**: a `card_freezes` table (history CR-311 doesn't ask for; the audit trail
  already records each freeze and unfreeze); a separate freeze service (splits the card's state
  changes across two services).
```

---

## The Two Checklists

Activity 02 uses these checklists at the two gates.

### Requirements

| # | Check | A draft that fails it |
|---|---|---|
| 1 | Every business rule in CR-2048 maps to at least one requirement | A rule with no requirement, or one requirement that merges two rules |
| 2 | Each requirement is testable: one condition, one observable outcome | "Handle invalid states appropriately", or a criterion with two outcomes |
| 3 | Boundaries are explicit: equal to the limit, the start of a new day | No criterion for the value exactly at a limit, or for the moment a period starts |
| 4 | Nothing outside the change request's scope | A notification, a log line, or a report the change request doesn't ask for |
| 5 | Open questions are answered by the product owner, not assumed | A glossary definition or an Assumptions entry that settles the open question |
| 6 | Terms are defined once and used the same way throughout | Two names for one total, or one word with two meanings |

### Design

| # | Check | A draft that fails it |
|---|---|---|
| 1 | Every requirement is covered by a component or step | A requirement no component or step cites |
| 2 | It follows the existing rule pattern (`PaymentContext`, `DEFAULT_RULES`, `REJECTION_TITLES`) | A check written in the router or the repository instead of a rule |
| 3 | Time comes from the injected clock, in UTC (ADR 0004) | A `datetime.now()` call anywhere outside `clock.py` |
| 4 | No new endpoint, table, or dependency unless a requirement needs one | A new table for a value a query can compute |
| 5 | Errors use the existing problem path (ADR 0002) and rejections are audited (ADR 0003) | An `HTTPException` built in the router, or an audit write outside the transaction |
| 6 | The testing strategy names where each requirement is tested, without a new dependency | A property-testing library, or a requirement with no named test |

Record each result, its evidence, and each approval in `notes/02-spec-review.md`.

---

## Summary

- A good requirement has one condition and one observable outcome, explicit boundaries, defined terms, and a source in the change request.
- Vague wording such as "handle invalid states appropriately" names no outcome; rewrite it as one criterion per outcome, list the boundary cases before you read the draft, and remove anything the change request puts out of scope.
- Open questions belong to their owner: tell the assistant to list them, get the answer, record it with its source, and check that it reached every dependent requirement.
- Review the design against the ADRs and the existing patterns: the injected clock, the rule pattern, problem details, audit in the same transaction, and no new table or dependency without need; for each check, find the design line that meets it and the ADR or code that confirms it.
- The two six-item checklists cover the requirements and design gates; record the results and the approvals in the notes file.
