# Design Document

## Overview

The daily limit is one more payment rule. It follows the existing pattern: the tier policy holds the
value, `PaymentService.submit` loads what the rule needs into `PaymentContext`, and a small rule function
in `DEFAULT_RULES` returns a violation. The existing rejection path (store as `rejected`, audit, 422
problem) handles the rest, so the API, the error mapping, and the tables don't change.

## Architecture

```
PaymentService.submit
  1. idempotency lookup            (unchanged: a replay returns before any rule runs)   Req 5
  2. load accounts, balance        (unchanged)
  3. now = clock.now(); day = UTC day containing now                                     Req 2.3
  4. Outbound_Total = completed payments from the debtor created in [day, day + 1 day)   Req 3
  5. first_violation(context)      (new rule after the tier maximum, before funds)       Req 2, 6
  6. store, ledger or not, audit, commit (unchanged)                                     Req 4.3
```

## Components and Interfaces

| Component | Change |
|---|---|
| `config.TierPolicy` | add `daily_outbound_limit_minor: int` (`gt=0`); set defaults in `default_tiers()` (Req 1) |
| `clock.start_of_utc_day(moment)` | new pure helper: midnight UTC of the day that contains `moment` (ADR 0004) |
| `repositories/payments.completed_outbound_total_minor(session, account_id, *, since, until)` | new query: `SUM(amount_minor)` of the debtor's `completed` payments with `since <= created_at < until` (Req 3) |
| `payment_rules.PaymentContext` | add `debtor_outbound_today_minor: int` |
| `payment_rules.within_daily_outbound_limit` | new rule: reject when `today + amount > limit`; the detail states `max(limit - today, 0)` with `format_minor` (Req 2, 4.2) |
| `payment_rules.REJECTION_TITLES` | add `"daily_outbound_limit_exceeded": "Daily outbound limit exceeded"` (Req 4.1) |
| `payment_rules.DEFAULT_RULES` | insert the new rule after `amount_within_tier_maximum`, before `sufficient_funds` (Req 6) |
| `PaymentService.submit` | read `now` before building the context; pass the total (Req 2.3, 3) |

## Data Models

No table or column changes. The total is computed from `payments` (status and `created_at`), not from
the ledger, because only payments carry their status, and not from a stored running total, which would
be a new table to keep consistent with the payments.

## Error Handling

The new code uses the existing 422 path in `api/payments.py`, which takes the title from
`REJECTION_TITLES` and adds `payment_id`. A replay of the stored rejection returns the same problem.

## Conformance

- ADR 0001: the limit and the total are integers in minor units, named `_minor`.
- ADR 0002: no new error handling; the problem `type` derives from the code.
- ADR 0003: the existing `payment.rejected` event records the rejection.
- ADR 0004: the day is computed from `clock.now()`; no `datetime.now()` outside `clock.py`.
- No new dependency.

## Testing Strategy

- `tests/test_daily_limit.py` (new, through the API, `FrozenClock`): reaching the limit exactly,
  exceeding it with the remaining amount in the detail, rejected and incoming payments not counting,
  the reset at 00:00 UTC, a replay after the limit, each tier's own limit, and the audit event.
- `tests/test_payment_rules.py`: the rule's boundary and its position before `insufficient_funds`,
  using `pytest.mark.parametrize` (no property-testing library).
