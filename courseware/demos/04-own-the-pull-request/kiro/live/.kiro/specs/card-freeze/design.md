# Design Document

## Overview

Freezing is a card state change, like closing, plus one authorization rule. It follows the existing
patterns: `CardService` owns the change and the audit event, `CardStateConflict` reports refused
changes as 409, and a rule function in `DEFAULT_RULES` declines with a code from `DECLINE_REASONS`.

## Components and Interfaces

| Component | Change |
|---|---|
| `models.Card` | status adds `frozen`; new nullable `frozen_reason` column |
| `authorization_rules` | `card_must_not_be_frozen` after `card_must_be_open`; `"card_frozen": "The card is frozen."` (Req 2) |
| `CardService.freeze(card_id, *, reason, actor)` | active → frozen; 409 `card_closed` / `card_already_frozen`; audit `card.frozen` with the reason (Req 1, 4, 5) |
| `CardService.unfreeze(card_id, *, actor)` | frozen → active; 409 `card_not_frozen`; audit `card.unfrozen` with the freeze reason (Req 3, 4, 5) |
| `CardService.close` | also clears `frozen_reason` (Req 4.4) |
| `schemas.FreezeRequest` | `reason: Literal["suspected_fraud", "misplaced", "customer_request"]` (Req 1.2: 400 from validation) |
| `schemas.CardOut` | adds `frozen_reason` |
| `api/cards.py` | `POST /cards/{id}/freeze`, `POST /cards/{id}/unfreeze` |

## Data Models

`cards.frozen_reason` (nullable string). The local `cards.db` is recreated by deleting it; tests use an
in-memory database.

## Conformance

ADR 0002 (409 via `CardStateConflict`; declines stay 200), ADR 0003 (audit in the same transaction),
ADR 0004 (no time logic added). No new dependency.

## Testing Strategy

`tests/test_card_freeze.py` through the API: freeze, decline while frozen, unfreeze, reason validation,
each 409, closing a frozen card, and both audit events. One parametrized case in
`tests/test_authorization_rules.py` for the rule.
