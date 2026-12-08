## Change request

Closes #41 (CR-2048)

## Approved specification

- Requirements: `.kiro/specs/daily-transfer-limit/requirements.md`
- Design: `.kiro/specs/daily-transfer-limit/design.md`
- Tasks: `.kiro/specs/daily-transfer-limit/tasks.md`

## What changed and why

Adds a daily outbound limit to each tier's `TierPolicy`: standard 5,000.00, premium 25,000.00, and
business 100,000.00. Before a payment is evaluated, the service totals the debtor's completed
payments for the day and rejects a payment over the limit with a 422 `daily_outbound_limit_exceeded`
problem whose detail states what remains. The existing rules and the idempotency replay are
unchanged.

## AI assistance

- Tool: Kiro
- Model: Auto
- Generated with the assistant: code, tests, this description
- [x] I have read every changed line and can explain it.

## Tests

- [x] New behavior has tests that fail without the change.
- [x] Test data is synthetic.

`.venv\Scripts\python -m pytest`: 46 passed, including a property-based test of the limit.

## Review checklist

- [x] The change matches the approved specification and nothing outside it.
- [x] It follows the decisions in `docs/adr/`.
- [x] No new dependency, or its approval is recorded in `dependency-policy.toml`.
- [x] No secrets, customer data, or production identifiers in code, tests, logs, or prompts.
