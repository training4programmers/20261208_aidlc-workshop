# Activity 04: Review of a teammate's CR-2048 pull request

**The pull request:** `review/PR-description.md` and `review/cr-2048.diff`: 11 files, on the service
as it was before CR-2048. I judged it against the approved spec and `docs/adr/`, not against
the code in this folder.

## What I checked first

Before reading the diff, from the approved spec:

1. A payment that reaches the limit exactly is allowed (FR-002).
2. An over-limit payment is stored as rejected and audited (FR-004, ADR 0003).
3. The day comes from the injected clock, as a UTC calendar day (FR-002, principle IV and ADR 0004).

## The AI review (Copilot Chat in Ask, with the review files, spec, plan, and constitution attached)

Copilot discussed all 11 files in the diff after one follow-up about `requirements.txt`.

| # | Copilot's finding | Verdict | Evidence I checked |
|---|---|---|---|
| 1 | `_check_daily_outbound_limit` reads `datetime.now(UTC)` for the day window | **Real, blocking**: principle IV and ADR 0004 | the `payment_service.py` hunk at `+138` |
| 2 | `>= limit` rejects a payment that reaches the limit exactly | **Real, blocking**: FR-002 allows it | the same hunk; `test_a_payment_at_the_limit_is_rejected` and the property test assert the opposite |
| 3 | The limit raises an error before the rules run, so no rejected payment is stored or audited | **Real, blocking**: FR-004 and ADR 0003 | the new call at `+85` runs before `Payment(...)` and `audit.record`; a retry with the same key is evaluated again |
| 4 | `hypothesis` is added with no entry in `dependency-policy.toml` | **Real, blocking** | `pyproject.toml` and `requirements.txt` hunks; the description ticks "No new dependency"; Hypothesis is MPL-2.0, which needs a legal review |
| 5 | Two concurrent payments from one account can both pass the check | **Real**, out of scope in CR-2048 | a comment naming follow-up CR-2061 |
| 6 | Store the limit in the database instead of settings | **Wrong**: the approved design keeps it in `TierPolicy` | none |

## What the AI missed

- `tests/test_conventions.py` now exempts `payment_service.py` from the clock check, so an existing
  test was weakened to let finding 1 through.
- `tests/test_accounts_api.py` lowers the rejected payment from 999,999 to 260,000. At 999,999 the
  limit fires first and nothing is stored, so the change hides finding 3.
- The check runs before the account checks and the per-payment maximum; FR-006 puts it after the
  maximum and before the funds check.
- No test sends several payments in one day or crosses midnight UTC. With `datetime.now`, no test
  could (FR-003).
- `docs/ARCHITECTURE.md` still lists the rules without the new one.

## Review comments

| File and line | Comment |
|---|---|
| `src/payments/services/payment_service.py` `+141` | Take the time from `self._clock.now()`, as every other timestamp does (principle IV and ADR 0004). |
| `src/payments/services/payment_service.py` `+143` | Use `>`: FR-002 allows a payment that reaches the limit exactly. |
| `src/payments/services/payment_service.py` `+85` | Make the limit a rule in `DEFAULT_RULES` after the per-payment maximum, so the payment is stored as rejected and audited like every other rejection (FR-004, FR-006). |
| `tests/test_conventions.py` `+19` | Revert the exemption; the clock check is how we enforce ADR 0004. |
| `tests/test_accounts_api.py` `+36` | Revert to 999,999; the test should still find a stored rejection. |
| `pyproject.toml` `+16` | Remove `hypothesis` and write the property cases with `pytest.mark.parametrize`, or add an approved entry; untick "No new dependency" until then. |
| `tests/test_daily_limit.py` | Add tests for payments that add up during the day and for the reset at midnight UTC, with the frozen clock. |
| (general) | Follow-up, not blocking: concurrent submissions (CR-2061). |

## Verdict

**Request changes.** Five blocking problems: the clock, the exact-limit boundary, the rejection that
isn't stored or audited, the weakened tests, and the unapproved dependency. The description's ticked
boxes for the spec, the ADRs, and the dependency don't hold.

## Governance check

- **Untrusted input:** I attached the teammate's description and diff for Copilot to review. Neither
  holds text addressed to an assistant, and Copilot followed no instruction from them.
- **Read-only review:** a new chat in **Ask**, which doesn't edit files; no file changed.
- **The approval:** Copilot's review was input to my verdict, not an approval; I checked each finding
  in the diff before I recorded it.
