# Tasks: Daily outbound transfer limit

**Input**: Design documents from `/specs/001-daily-transfer-limit/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: In the task that makes each behavior reachable (constitution principle VI). Each task updates
the existing tests its change breaks, so the suite passes after every task. No new dependency;
property-style cases use `pytest.mark.parametrize`.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to

## Phase 1: Foundational

- [X] T001 Add `daily_outbound_limit_minor` (`gt=0`) to `TierPolicy` with defaults standard 500000,
  premium 2500000, business 10000000 in src/payments/config.py, and to the `context()` helper's policy
  in tests/test_payment_rules.py; existing tests stay green (FR-001)
- [X] T002 [P] Add `start_of_utc_day` to src/payments/clock.py and `completed_outbound_total_minor`
  (completed payments sent by the account in `[since, until)`) to
  src/payments/repositories/payments.py; tested through the API in T004 (FR-002, FR-003)
- [X] T003 Add `debtor_outbound_today_minor` to `PaymentContext` in
  src/payments/services/payment_rules.py, and load it in `PaymentService.submit` in
  src/payments/services/payment_service.py for the current UTC day from the injected clock, after the
  idempotency lookup; add the field to the `context()` helper in tests/test_payment_rules.py; existing
  tests stay green (FR-002, FR-005)

## Phase 2: User Stories 1 to 3 - Enforce the daily limit (P1 to P3)

- [X] T004 [US1] [US2] [US3] Add the `within_daily_outbound_limit` rule, its title, and its place after
  `amount_within_tier_maximum` and before `sufficient_funds` in src/payments/services/payment_rules.py;
  parametrized boundary and order cases in tests/test_payment_rules.py; API tests in
  tests/test_daily_limit.py for reaching and exceeding the limit, the remaining amount, the midnight
  reset, each tier, the audit event, rejected and incoming payments not counting, and a replay after
  the limit (FR-002 to FR-006)
- [X] T005 [US1] Update the rules table in docs/ARCHITECTURE.md, the configuration row in README.md,
  and CHANGELOG.md (FR-001, FR-002, FR-006)

## Dependencies & Execution Order

T001 → T002 → T003 → T004 → T005. Implement and review one task at a time.
