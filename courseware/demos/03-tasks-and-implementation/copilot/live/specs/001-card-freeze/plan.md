# Implementation Plan: Freeze and unfreeze a card

**Branch**: `001-card-freeze` | **Date**: 2026-11-17 | **Spec**: [spec.md](spec.md)

## Summary

Add `frozen` as a card state managed by two new `CardService` methods, refused changes as
`CardStateConflict` (409), and a `card_must_not_be_frozen` rule after `card_must_be_open`. Two new
endpoints; one new nullable column.

## Technical Context

**Language/Version**: Python 3.11 or later · **Primary Dependencies**: FastAPI, Pydantic v2, SQLAlchemy 2.1 (no
new ones) · **Storage**: SQLite; adds `cards.frozen_reason` · **Testing**: pytest, `TestClient` ·
**Project Type**: web service

## Constitution Check

| Principle | Status |
|---|---|
| I. Money in minor units (no amounts added) | PASS |
| II. Problem details; declines stay 200 | PASS |
| III. Audited in the same transaction | PASS |
| IV. Injected clock (no time logic added) | PASS |
| V. No card data beyond token and last four | PASS |
| VI. Tests through the API | PASS |

## Project Structure

```text
src/cards/models.py                       # frozen status, frozen_reason
src/cards/services/authorization_rules.py # card_must_not_be_frozen, card_frozen reason
src/cards/services/card_service.py        # freeze, unfreeze (audits card.frozen, card.unfrozen), close clears the reason
src/cards/schemas.py                      # FreezeRequest, CardOut.frozen_reason
src/cards/api/cards.py                    # two endpoints
tests/test_card_freeze.py                 # new
tests/test_authorization_rules.py         # one parametrized case
```

## Complexity Tracking

None.
