# Research: Daily outbound transfer limit

## Decision 1: Where the day boundary comes from

- **Decision**: `start_of_utc_day(clock.now())`, a pure helper in `clock.py`; the window is
  `[start, start + 1 day)`.
- **Rationale**: ADR 0004 makes the injected clock the only time source and requires UTC; the product
  owner fixed the day as the UTC calendar day.
- **Alternatives considered**: `datetime.now(UTC).date()` in the rule (breaks ADR 0004 and makes the
  midnight test impossible); the account's local time zone (rejected by the product owner).

## Decision 2: How the total is computed

- **Decision**: a repository query, `SUM(amount_minor)` over the debtor's `completed` payments created
  in the window.
- **Rationale**: only payments carry their status, so rejected payments are easy to exclude; the
  ledger has no status.
- **Alternatives considered**: summing ledger debits (can't tell rejected from completed without a
  join); a running `daily_totals` table (more state to keep consistent, not needed at current volumes).

## Decision 3: Where the rule runs

- **Decision**: a rule function after `amount_within_tier_maximum` and before `sufficient_funds`, with
  the total loaded into `PaymentContext`.
- **Rationale**: matches the existing rule pattern and CR-2048 rule 6; rules don't query the database.
- **Alternatives considered**: a check in the router (violates the layering); a check before the
  idempotency lookup (would reject replays, breaking FR-005).
