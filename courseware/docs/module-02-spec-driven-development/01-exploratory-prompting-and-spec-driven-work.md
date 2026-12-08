# Exploratory Prompting and Spec-Driven Work

## Introduction

There are two ways to ask an AI assistant for a change. An **exploratory prompt** states the intent in a sentence or two and leaves every other decision to the assistant; you judge the result by reading it and running it. **Spec-driven work** writes the decisions down first, as requirements and a design that a person reviews and approves, and the assistant then implements against them.

[Demo 02](../../demos/02-requirements-and-design/) starts with a one-shot attempt at CR-311 (freeze and unfreeze a card) on the Cards service, then writes the requirements and design for the same change in Kiro and in Spec Kit. In [Activity 02](../../activities/02-requirements-and-design/) you write and approve the requirements and design for CR-2048 on the Payments service.

---

## What an Exploratory Prompt Does Well

An exploratory prompt is fast, and its output is cheap to discard. That suits work whose result you read or throw away rather than ship:

- **Spikes.** A spike is a short, time-boxed experiment that answers one question, such as whether an existing query can be reused for a new rule. Run it on a branch you delete afterward, and keep the answer in your notes.
- **Questions about the code.** Where a value is set, what calls a function, what a change would break. You check the answer against the code, so a wrong answer costs a few minutes.
- **Throwaway code.** A script that generates synthetic test data, a prototype screen to discuss with a stakeholder, a one-off query against a local database.
- **Small, local edits.** A rename, a log message, a docstring: changes small enough that the diff shows every decision and one review covers it.

In each case, either nothing depends on the output after today or a reviewer can see every decision in one small diff.

---

## Where It Fails on an Existing Service

A change to an existing service has to satisfy rules the prompt doesn't mention: the business rules in the change request and the architecture decisions the service already follows. One exploratory prompt, "add freeze and unfreeze to cards", produced this for the Cards service (the full file is Demo 02's `assets/one-shot-freeze.py`):

```python
@router.post("/cards/{card_id}/freeze")
def freeze(card_id: str, session: SessionDep, reason: str = "lost"):
    card = cards_repo.get(session, card_id)
    if card is None:
        raise HTTPException(status_code=404, detail="Card not found")
    card.status = "frozen"
    card.frozen_at = datetime.now()
    session.commit()
    return {"id": card.id, "status": card.status, "reason": reason}


@router.post("/cards/{card_id}/unfreeze")
def unfreeze(card_id: str, session: SessionDep):
    card = cards_repo.get(session, card_id)
    card.status = "active"
    session.commit()
    return {"id": card.id, "status": card.status}
```

It imports cleanly and reads like typical FastAPI code, but nothing registers the router, so neither endpoint is reachable. Measured against CR-311 and the service's ADRs, it's also wrong in nine places:

| Problem in the one-shot code | What CR-311 and the service require |
|---|---|
| `datetime.now()` reads the system clock and returns a naive local time | ADR 0004: time comes only from the injected `Clock`, in UTC |
| `frozen_at` isn't a column on `Card`, so the assignment is never stored | Model changes named in a reviewed design |
| `reason` is a query parameter that defaults to `"lost"`, accepts any string, and is never stored | Rule 1: one of `suspected_fraud`, `misplaced`, or `customer_request`, kept with the freeze |
| Neither endpoint writes an audit event or captures the caller (`X-Actor`) | ADR 0003 and rule 5: audited with the agent and the reason, in the same transaction |
| A closed card can be frozen, and unfreeze sets any card back to `active`, which reopens a closed card | Rule 4: refused changes are 409 conflicts; closing a card is final |
| Unfreezing an unknown card id fails with a server error | `CardService.get` raises `CardNotFound`, a 404 |
| No authorization rule changes: `card_must_be_open` declines only closed cards, so purchases on a frozen card are still approved | Rule 2: decline with `card_frozen` |
| The router changes state, commits, and builds its own `HTTPException` | `CardService` owns the transaction; `api/errors.py` builds every error (ADR 0002) |
| No tests | Every new behavior has a test that fails without the change |

The prompt also never surfaced CR-311's open question, who may unfreeze a card frozen for suspected fraud. The code answers it by letting any caller unfreeze any card, and nobody who owns that decision made it.

The result is typical of a one-line prompt: the assistant fills each gap with the most common pattern it has seen, and common FastAPI examples call `datetime.now()`, raise `HTTPException` in the router, and commit in the endpoint. The context files from Module 1 reduce this, but they hold the service's standards rather than this change's business rules, so the reviewer is left to find every problem in the diff with nothing written down to check it against.

---

## What a Spec Adds

A spec records the decisions before any code exists, in files a person reviews:

- **Requirements** state what the change must do, one testable statement at a time, including the boundaries and the out-of-scope list from the change request.
- **Answers to open questions** come from the person who owns them and are recorded in the requirements, so the assistant doesn't choose.
- **A design** names the components that change and shows that they follow the existing patterns and ADRs.
- **An approval** at each stage, recorded on the change request, comes before the next stage starts.

The Cards spec from Demo 02 closes the one-shot's gaps before there's any code to review. Two of its acceptance criteria cover the invalid state changes:

```markdown
4.1 IF an Agent freezes a closed card, THEN THE Cards_Service SHALL respond with 409 `card_closed`.
4.3 IF an Agent unfreezes a card that isn't frozen, THEN THE Cards_Service SHALL respond with 409
    `card_not_frozen`.
```

A row from its design puts the change in the service layer, with its audit event and the requirements it serves:

```markdown
| `CardService.freeze(card_id, *, reason, actor)` | active → frozen; 409 `card_closed` / `card_already_frozen`; audit `card.frozen` with the reason (Req 1, 4, 5) |
```

Each line is something a reviewer can later check against a test or a hunk. The cost is time before implementation: two short documents to write, review, and approve. For a change with business rules in a regulated service, that time is usually less than the review and rework a one-shot diff needs, and the approved documents remain as evidence of what was agreed.

---

## Choosing Between Them

Decide by what happens to the output and who depends on it:

| Situation | Approach | Reason |
|---|---|---|
| A question about how the code works | Exploratory | You verify the answer against the code, and nothing ships |
| A spike to test whether an approach is feasible | Exploratory, on a branch you delete | The output is an answer in your notes |
| A data generator, a prototype for discussion, a one-off script | Exploratory | Nothing depends on it after today |
| A rename, a message, a docstring | Exploratory, then the normal pull request review | The diff shows every decision |
| A change request with business rules | Spec-driven | Each rule has to be stated, tested, and traced |
| A change to money, audit, access, or time handling | Spec-driven | Conformance with the ADRs has to be shown before code exists |
| A change with an open question | Spec-driven | The owner answers it, and the answer is recorded |
| Work that spans sessions, people, or tools | Spec-driven | The spec stays in the repository for the next session, person, or tool |
| Any change an auditor may ask about later | Spec-driven | The approvals are the evidence |

A spike can also settle a design question for spec-driven work, such as whether an existing query can carry a new total; the answer goes into the design as a decision with its alternatives, and you delete the spike's code.

---

## Summary

- An exploratory prompt suits spikes, questions about the code, throwaway code, and small edits whose diff shows every decision.
- On a change to an existing service, a one-line prompt fills each gap with a common pattern: the Cards one-shot used the system clock, invented a field, skipped audit and validation, allowed invalid state changes, and answered the open question without asking.
- A spec records the requirements, the owners' answers to open questions, and a design that follows the ADRs, each approved before the next stage.
- Choose by what happens to the output: if it ships into a service with business rules or standards, write and approve the spec first.
- A spike's answer can become a design decision; its code is deleted.
