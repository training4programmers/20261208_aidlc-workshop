## Change request

CR-311: Freeze and unfreeze a card

## Approved specification

- Requirements: `specs/001-card-freeze/spec.md`
- Design: `specs/001-card-freeze/plan.md` and `data-model.md`
- Tasks: `specs/001-card-freeze/tasks.md`

## What changed and why

Adds a `frozen` card state: `POST /cards/{id}/freeze` with a reason and `POST /cards/{id}/unfreeze`.
A frozen card declines every authorization with `card_frozen`. Refused state changes are 409s with
their own codes; both actions are audited. Adds the nullable `cards.frozen_reason` column.

Known limitation (out of scope in CR-311): any caller can unfreeze a card frozen for suspected fraud.
Follow-up: CR-318.

## AI assistance

- Tool: GitHub Copilot in VS Code (Agent, Manual permissions) with Spec Kit 1.4.0
- Model: Auto
- Generated with the assistant: spec, plan, tasks, code, tests, this description; edited and reviewed
  by me.
- [x] I have read every changed line and can explain it.

## Tests

- [x] New behavior has tests that fail without the change (`tests/test_card_freeze.py`).
- [x] Test data is synthetic.

## Review checklist

- [x] The change matches the approved specification and nothing outside it.
- [x] It follows the decisions in `docs/adr/`.
- [x] No new dependency, or its approval is recorded in `dependency-policy.toml`.
- [x] No secrets, customer data, or production identifiers in code, tests, logs, or prompts.
