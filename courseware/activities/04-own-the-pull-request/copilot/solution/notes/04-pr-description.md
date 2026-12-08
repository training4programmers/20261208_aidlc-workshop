## Change request

CR-2048: Daily outbound transfer limit

## Approved specification

- Requirements: `specs/001-daily-transfer-limit/spec.md`
- Design: `specs/001-daily-transfer-limit/plan.md` and `data-model.md`
- Tasks: `specs/001-daily-transfer-limit/tasks.md`

## What changed and why

Adds a daily outbound limit per tier (`TierPolicy.daily_outbound_limit_minor`). A payment that would
take the account's completed outbound payments for the UTC day over the limit is rejected with
`daily_outbound_limit_exceeded`: stored, audited, and returned as the existing 422 problem with the
amount that remains. Replays return their original result. No endpoint, table, or dependency change.

Known limitation (out of scope in CR-2048): concurrent submissions from one account can both pass the
check. Follow-up: CR-2061.

## AI assistance

- Tool: GitHub Copilot in VS Code (Agent, Manual permissions) with Spec Kit 1.4.0
- Model: Auto
- Generated with the assistant: spec, plan, tasks, code, tests; I edited each and wrote this
  description.
- [x] I have read every changed line and can explain it.

## Tests

- [x] New behavior has tests that fail without the change (`tests/test_daily_limit.py`).
- [x] Test data is synthetic.

## Review checklist

- [x] The change matches the approved specification and nothing outside it.
- [x] It follows the decisions in `docs/adr/`.
- [x] No new dependency, or its approval is recorded in `dependency-policy.toml`.
- [x] No secrets, customer data, or production identifiers in code, tests, logs, or prompts.
