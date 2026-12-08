# Tasks: Freeze and unfreeze a card

**Input**: Design documents from `/specs/001-card-freeze/`

**Tests**: In the task that makes each behavior reachable (constitution principle VI). No new
dependency.

## Format: `[ID] [P?] [Story] Description`

## Phase 1: User Story 1 - Freeze a misplaced card (P1)

- [X] T001 [US1] Add `frozen_reason` and the `frozen` status in src/cards/models.py, the
  `card_must_not_be_frozen` rule and `card_frozen` reason in src/cards/services/authorization_rules.py;
  a parametrized case in tests/test_authorization_rules.py (FR-002)
- [X] T002 [US1] Add `freeze` and `unfreeze` to `CardService` with the three 409 conflicts and both
  audit events, and clear the reason in `close`, in src/cards/services/card_service.py; tested through
  the API in T003 (FR-001, FR-003, FR-004, FR-005)
- [X] T003 [US1] Add `FreezeRequest`, `CardOut.frozen_reason`, and the two endpoints in
  src/cards/schemas.py and src/cards/api/cards.py; API tests in tests/test_card_freeze.py for freezing,
  the decline, unfreezing, the 400 and 409 refusals, closing a frozen card, and the audit events
  (FR-001 to FR-005)
- [X] T004 [US1] Update docs/ARCHITECTURE.md and CHANGELOG.md (FR-001, FR-002)
