# Implementation Plan: Freeze and unfreeze a card

## Overview

Four tasks, with each behavior's tests in the task that makes it reachable: the model and rule, the
service methods, the endpoints with their API tests, then the docs. No new dependency.

## Tasks

- [x] 1. Add the frozen state and the decline rule
  - `Card.frozen_reason` (nullable) and the `frozen` status; `card_must_not_be_frozen` after
    `card_must_be_open`; `"card_frozen"` in `DECLINE_REASONS`.
  - Files: `src/cards/models.py`, `src/cards/services/authorization_rules.py`,
    `tests/test_authorization_rules.py`
  - Tests: a parametrized `card_frozen` case.
  - _Requirements: 2.1_

- [x] 2. Freeze and unfreeze in `CardService`
  - `freeze(card_id, *, reason, actor)` and `unfreeze(card_id, *, actor)` with `CardStateConflict` for
    `card_closed`, `card_already_frozen`, `card_not_frozen`; audit `card.frozen` and `card.unfrozen`
    with the reason; `close` clears the reason.
  - Files: `src/cards/services/card_service.py`
  - Tests: the existing service tests stay green; the endpoints in task 3 make these methods
    reachable, and that task's API tests cover them.
  - _Requirements: 1.1, 3.1, 4.1, 4.2, 4.3, 4.4, 5.1_

- [x] 3. Expose the endpoints and test them through the API
  - `FreezeRequest` with the three reasons; `CardOut.frozen_reason`; `POST /cards/{id}/freeze` and
    `POST /cards/{id}/unfreeze`.
  - Files: `src/cards/schemas.py`, `src/cards/api/cards.py`, `tests/test_card_freeze.py`
  - Tests: freezing with a reason, a missing or unknown reason (400), the `card_frozen` decline,
    unfreezing, the three 409 conflicts, closing a frozen card, and both audit events.
  - _Requirements: 1.1, 1.2, 2.1, 3.1, 4.1, 4.2, 4.3, 4.4, 5.1_

- [x] 4. Update the docs
  - The lifecycle and rules table in `docs/ARCHITECTURE.md`; `CHANGELOG.md`.
  - Files: `docs/ARCHITECTURE.md`, `CHANGELOG.md`
  - Tests: none; the suite stays green.
  - _Requirements: 1.1, 2.1_
