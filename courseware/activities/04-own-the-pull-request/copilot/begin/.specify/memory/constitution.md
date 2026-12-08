# Payments Service Constitution

## Core Principles

### I. Money is integer minor units

Every amount is an `int` in the currency's minor units: in the API, the database, configuration, and
calculations. Names that hold amounts end in `_minor`. No float or decimal type ever holds an amount.
Source: `docs/adr/0001-money-in-integer-minor-units.md`.

### II. Errors are problem details

Every error response is `application/problem+json`, built only in `api/errors.py`: 400 malformed
request, 404 unknown account or payment, 409 reused idempotency key, 422 business-rule rejection. A
rejected payment is stored as `rejected` and the problem carries `payment_id`. A new rejection reason is
a new code with a title in `REJECTION_TITLES`. Source: `docs/adr/0002-problem-details-for-errors.md`.

### III. Every state change is audited in the same transaction

The service layer records an audit event with `audit.record` for every state change, including every
rejection, in the transaction that makes the change. Replays change nothing and record nothing.
Source: `docs/adr/0003-audit-every-state-change.md`.

### IV. Time comes from the injected clock, in UTC

`clock.Clock` is the only source of the current time, and every datetime is timezone-aware UTC. No
code outside `clock.py` reads the system time. Source: `docs/adr/0004-injected-utc-clock.md`.

### V. Rules are small functions in a fixed order

A business rule is a function over `PaymentContext` in `services/payment_rules.py`, placed in
`DEFAULT_RULES` at the position that decides which rejection a caller sees. Rules never query the
database; `PaymentService.submit` loads what they need. Routers hold no rules; repositories never commit.

### VI. Tests prove behavior with synthetic data

Every new behavior has a test that fails without the change, through the API where the behavior is
visible there. Tests use the synthetic seed accounts, an in-memory database, and `FrozenClock`. No real
customer data appears in code, tests, fixtures, or prompts.

## Additional Constraints

- No new dependency without an approval recorded in `dependency-policy.toml` (license and review
  reference) in the same pull request. Property-style tests use `pytest.mark.parametrize`.
- Changes stay inside the approved specification; unrelated refactoring goes in its own change.

## Development Workflow

Each change follows the four stages, with a human approval between each: requirements (`spec.md`),
design (`plan.md` and its artifacts), tasks (`tasks.md`), implementation one task at a time. The
approver records each approval, naming the artifact and what was checked, before the next stage starts.
The pull request links the change request, the spec, and the approvals, and needs a passing CI run and
an approving human review.

## Governance

This constitution follows the ADRs in `docs/adr/`; where they disagree, the ADR wins and this file is
amended. Amendments are made by pull request with an approving review and a version bump.

**Version**: 1.0.0 | **Ratified**: 2026-11-17 | **Last Amended**: 2026-11-17
