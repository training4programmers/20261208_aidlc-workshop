# Implementation Plan: Daily outbound transfer limit

**Branch**: `001-daily-transfer-limit` | **Date**: 2026-11-17 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-daily-transfer-limit/spec.md`

## Summary

Add the daily outbound limit as one more payment rule in the existing pattern: the limit lives in
`TierPolicy`, `PaymentService.submit` loads the debtor's completed outbound total for the current UTC
day into `PaymentContext`, and a new rule in `DEFAULT_RULES` returns a violation. The existing rejection
path stores, audits, and returns the 422 problem. No endpoint, table, or dependency changes.

## Technical Context

**Language/Version**: Python 3.11 or later

**Primary Dependencies**: FastAPI, Pydantic v2, pydantic-settings, SQLAlchemy 2.1 (no new ones)

**Storage**: SQLite through SQLAlchemy; no schema change

**Testing**: pytest with `TestClient`, in-memory SQLite, `FrozenClock`; `tests/test_daily_limit.py`
covers FR-001 to FR-005 through the API, and `tests/test_payment_rules.py` covers FR-002's boundary
and FR-006's order with `pytest.mark.parametrize`

**Target Platform**: Linux container behind the API gateway

**Project Type**: web service

**Performance Goals**: one extra indexed-range `SUM` query per payment

**Constraints**: ADRs 0001 to 0004; UTC day boundary from the injected clock

**Scale/Scope**: 5 source files and 2 test files

## Constitution Check

| Principle | Check | Status |
|---|---|---|
| I. Money is integer minor units | limit and total are `int`, named `_minor` | PASS |
| II. Errors are problem details | new code and title in `REJECTION_TITLES`; no API change | PASS |
| III. Audited in the same transaction | the existing `payment.rejected` event | PASS |
| IV. Time from the injected clock, UTC | `clock.now()` in `submit`; `start_of_utc_day` helper in `clock.py` | PASS |
| V. Rules are ordered functions | `within_daily_outbound_limit` after the tier maximum, before funds | PASS |
| VI. Tests with synthetic data | API tests on the seed accounts with `FrozenClock` | PASS |
| No new dependency | none | PASS |

## Project Structure

### Documentation (this feature)

```text
specs/001-daily-transfer-limit/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/post-payments.md
└── tasks.md             # /speckit-tasks
```

### Source Code (repository root)

```text
src/payments/
├── config.py                      # TierPolicy.daily_outbound_limit_minor + defaults
├── clock.py                       # start_of_utc_day()
├── repositories/payments.py       # completed_outbound_total_minor()
├── services/payment_rules.py      # context field, rule, title, order
└── services/payment_service.py    # load the total into the context
tests/
├── test_daily_limit.py            # new: through the API
└── test_payment_rules.py          # rule boundary and order
```

**Structure Decision**: Single project; changes stay in the existing layers.

## Complexity Tracking

None.
