# Implementation Plan: Daily outbound transfer limit

## Overview

Five tasks in dependency order: the setting, the day's total, the total loaded into the rule context,
the rule with its tests, then the docs. Each task updates the existing tests its change breaks, so the
suite passes after every task. No new dependency; property-style cases use `pytest.mark.parametrize`.
Run `.venv\Scripts\python -m pytest` and `.venv\Scripts\python -m ruff check` after every task.

## Tasks

- [x] 1. Add the daily limit to the tier policy
  - Add `daily_outbound_limit_minor: int` (`gt=0`) to `TierPolicy` and set the defaults in
    `default_tiers()`: standard 500000, premium 2500000, business 10000000.
  - Update the `PAYMENTS_TIERS` example in the module docstring.
  - The field is required, so add it to the policy in the `context()` helper in
    `tests/test_payment_rules.py`.
  - Files: `src/payments/config.py`, `tests/test_payment_rules.py`
  - Tests: the existing suite stays green.
  - _Requirements: 1.1, 1.2_

- [x] 2. Compute the debtor's completed outbound total for a UTC day
  - Add `start_of_utc_day(moment)` to `src/payments/clock.py` (pure; no system time).
  - Add `completed_outbound_total_minor(session, account_id, *, since, until)` to
    `src/payments/repositories/payments.py`: the sum of the account's `completed` payments with
    `since <= created_at < until`.
  - Files: `src/payments/clock.py`, `src/payments/repositories/payments.py`
  - Tests: nothing reaches the query until the rule in task 4, whose API tests cover it;
    `tests/test_conventions.py` stays green.
  - _Requirements: 2.3, 3.1, 3.2_

- [x] 3. Load the day's total into the rule context
  - Add `debtor_outbound_today_minor` to `PaymentContext`. In `PaymentService.submit`, read `now` from
    the clock before building the context, and pass the total for `[start_of_utc_day(now), +1 day)`.
    The idempotency lookup stays first.
  - The field is required, so add it to the `context()` helper in `tests/test_payment_rules.py`.
  - Files: `src/payments/services/payment_rules.py`, `src/payments/services/payment_service.py`,
    `tests/test_payment_rules.py`
  - Tests: the existing service and API tests stay green.
  - _Requirements: 2.3, 3.1, 5.1_

- [x] 4. Add the daily-limit rule
  - Add the `within_daily_outbound_limit` rule (detail states what remains, with `format_minor`), its
    title in `REJECTION_TITLES`, and its place in `DEFAULT_RULES` after `amount_within_tier_maximum`
    and before `sufficient_funds`.
  - Files: `src/payments/services/payment_rules.py`, `tests/test_payment_rules.py`,
    `tests/test_daily_limit.py`
  - Tests: in `tests/test_payment_rules.py`, the rule's parametrized case, reaching the limit exactly,
    the limit reported before insufficient funds, and the new code in the titles check; in
    `tests/test_daily_limit.py`, through the API, reaching the limit, exceeding it with the remaining
    amount, rejected and incoming payments not counting, the reset at 00:00 UTC, a replay after the
    limit, each tier's limit, and the audit event.
  - _Requirements: 2.1, 2.2, 2.3, 3.1, 3.2, 4.1, 4.2, 4.3, 5.1, 6.1_

- [x] 5. Update the docs
  - Update the rules table in `docs/ARCHITECTURE.md`, the configuration row in `README.md`, and
    `CHANGELOG.md`.
  - Files: `docs/ARCHITECTURE.md`, `README.md`, `CHANGELOG.md`
  - Tests: none; the suite stays green.
  - _Requirements: 1.1, 2.1, 6.1_
