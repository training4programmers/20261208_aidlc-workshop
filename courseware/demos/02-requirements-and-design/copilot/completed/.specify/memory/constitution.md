# Cards Service Constitution

## Core Principles

### I. Money is integer minor units

Every amount is an `int` in minor units, named `_minor`. Source: `docs/adr/0001-money-in-integer-minor-units.md`.

### II. Errors are problem details; declines are not errors

Errors are `application/problem+json` from `api/errors.py`: 400 malformed, 404 unknown card, 409 when the
card's state doesn't allow the change (`CardStateConflict`). An authorization decision is always 200; a
decline carries a code from `DECLINE_REASONS`. Decline codes are added, never renamed. Source:
`docs/adr/0002-problem-details-for-errors.md`.

### III. Every state change and decision is audited

`CardService` records an audit event with `audit.record` in the same transaction as every state change
and every authorization decision. Details hold identifiers and codes (such as a decline code), never a
card number or token. Source: `docs/adr/0003-audit-every-state-change.md`.

### IV. Time comes from the injected clock, in UTC

Only `clock.py` reads the system time; every datetime is aware UTC. Source:
`docs/adr/0004-injected-utc-clock.md`.

### V. No card data beyond the token and last four

The service never stores, logs, or returns a full card number; the token is never returned. Test data
is synthetic and contains no valid card numbers.

### VI. Tests prove behavior

Every new behavior has a test that fails without the change, through the API where the behavior is
visible there, using the synthetic seed cards and `FrozenClock`.

## Additional Constraints

No new dependency without an approval recorded in `dependency-policy.toml`. Changes stay inside the
approved specification.

## Development Workflow

Requirements (`spec.md`), design (`plan.md`), tasks (`tasks.md`), then implementation one task at a
time, with a human approval recorded on the change-request issue between each stage. The pull request
needs a passing CI run and an approving human review.

## Governance

The ADRs in `docs/adr/` win over this file; amendments are made by reviewed pull request with a version
bump.

**Version**: 1.0.0 | **Ratified**: 2026-11-17 | **Last Amended**: 2026-11-17
