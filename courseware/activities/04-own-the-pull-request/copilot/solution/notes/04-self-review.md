# Activity 04: Self-review of CR-2048

**The change:** 10 app files (5 in `src/`, 2 in `tests/`, `docs/ARCHITECTURE.md`, `README.md`,
`CHANGELOG.md`), plus the spec and the notes. `.venv\Scripts\python -m pytest -q`: 53 passed.

## My review, before anyone else's

| # | Check | Result and evidence |
|---|---|---|
| 1 | The change does what the approved spec says, and nothing else | Every changed file maps to a task in `tasks.md`; no unrelated edits |
| 2 | Edge cases from the spec are tested | `test_payments_that_reach_the_limit_exactly_are_allowed`, `test_the_limit_resets_at_midnight_utc`, `test_rejected_payments_do_not_count`, `test_incoming_payments_do_not_count`, `test_a_replay_of_an_earlier_payment_still_succeeds` |
| 3 | Existing tests weren't weakened | every existing test in `tests/test_payment_rules.py` still asserts what it did; the helper fills the two new fields and the title test's set gains the new code |
| 4 | The constitution and ADRs hold | minor units, problem path, audit, injected clock; `test_conventions.py` green |
| 5 | No new dependency | `pyproject.toml` and `requirements.txt` aren't among the changed files |
| 6 | No secrets or real data | the tests use the synthetic seed accounts `ACC-1001` and `ACC-1003` and the actor `teller-17`; no tokens or names in the new strings |

## Built versus approved

| FR | Built in | Tested by |
|---|---|---|
| FR-001 | `config.py` (`TierPolicy`) | `test_each_tier_has_its_own_limit` |
| FR-002 | `services/payment_rules.py` | `test_a_payment_over_the_limit_is_rejected_with_what_remains`, `test_payments_that_reach_the_limit_exactly_are_allowed`, `test_the_limit_resets_at_midnight_utc` |
| FR-003 | `repositories/payments.py` | `test_rejected_payments_do_not_count`, `test_incoming_payments_do_not_count` |
| FR-004 | `services/payment_service.py` | `test_a_payment_over_the_limit_is_rejected_with_what_remains`, `test_the_rejection_is_audited` |
| FR-005 | `services/payment_service.py` (lookup first) | `test_a_replay_of_an_earlier_payment_still_succeeds` |
| FR-006 | `services/payment_rules.py` (`DEFAULT_RULES`) | `test_the_daily_limit_is_reported_before_insufficient_funds` |

Nothing is built that no requirement names: every file in the table below maps to a requirement or an ADR.

## Explain it back

| File | What changed and why |
|---|---|
| `config.py` | `TierPolicy` gains the limit so operations can change it (FR-001) |
| `clock.py` | `start_of_utc_day` turns `clock.now()` into the window start (principle IV) |
| `repositories/payments.py` | sums the debtor's completed payments in `[since, until)` (FR-003) |
| `services/payment_rules.py` | the rule, its title, and its place before the funds check (FR-002, FR-004, FR-006) |
| `services/payment_service.py` | loads the total after the idempotency lookup (FR-002, FR-005) |
| `tests/test_payment_rules.py` | the helper fills the new fields; cases for the rule, the exact limit, and the order before the funds check (FR-002, FR-006) |
| `tests/test_daily_limit.py` | each FR through the API |

## Governance check

- **Accountability:** I can explain every changed line (table above); the PR description names me as
  author.
- **Mandatory review:** the description is ready for a reviewer; in our team a colleague approves
  before the change merges. Copilot's review of the teammate's pull request was input to my verdict,
  not an approval, and Copilot approvals stay off.
- **Agentic risks:** Manual permissions for the whole activity; Ask mode changes no files and ran no
  commands. My changed files and the teammate's diff contain no instructions aimed at an assistant (I
  checked the new strings, comments, and the PR description).
