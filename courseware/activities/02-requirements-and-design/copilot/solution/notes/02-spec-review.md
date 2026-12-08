# Activity 02: Spec review

**Change request:** CR-2048 · **Spec:** `specs/001-daily-transfer-limit/` ·
**Tool:** GitHub Copilot (Agent) with Spec Kit 1.4.0 · **Model:** Auto

## Boundary cases (listed before reading the draft)

| # | Rule | Case | A test asserts | Covered by |
|---|---|---|---|---|
| 1 | 2 | Today's total plus the payment equals the limit | Completed | FR-002; User Story 1, scenario 2 |
| 2 | 2 | One minor unit over the limit | Rejected, `daily_outbound_limit_exceeded` | FR-002; Edge Cases |
| 3 | 2 | The first payment of a new day, after the limit was reached the day before | Completed | User Story 1, scenario 3 (added) |
| 4 | 2, 4 | A payment when the limit is already used up | Rejected; the detail says 0.00 remains | FR-002, FR-004 |
| 5 | 3 | A payment rejected earlier today | Not counted in the total | FR-003; User Story 2, scenario 1 |
| 6 | 3 | A payment the account received today | Not counted in the total | FR-003; User Story 2, scenario 2 |
| 7 | 5 | A replay of a completed payment after the limit is reached | The original result | FR-005; User Story 3, scenario 1 |

## Requirements review (`spec.md`)

| # | Check | Result |
|---|---|---|
| 1 | Every business rule in CR-2048 maps to at least one requirement | Rules 1 to 6 map to FR-001 to FR-006 |
| 2 | Each requirement is testable: one condition, one observable outcome | The draft's FR-004 said a rejection "MUST inform the caller"; rewritten as a 422 problem with code `daily_outbound_limit_exceeded` whose detail states the amount remaining today. `checklists/requirements.md` still ticks "No implementation details"; FR-004 now names the 422 problem, so that tick was the assistant's and no longer holds |
| 3 | Boundaries are explicit: equal to the limit, the start of a new day | Case 3 had no scenario; added User Story 1 scenario 3 after the day was answered |
| 4 | Nothing outside the change request's scope | None found: no per-customer limits, notifications, or cross-currency totals, and Edge Cases lists concurrent submissions as out of scope |
| 5 | Open questions are answered by the product owner, not assumed | `/speckit-specify` marked the day NEEDS CLARIFICATION; `/speckit-clarify` asked it and I gave the product owner's answer, then added "(answered by the product owner)" to the Clarifications entry |
| 6 | Terms are defined once and used the same way throughout | One scenario said "daily spend"; changed to "completed outbound payments", the term used throughout |

**Approved:** `spec.md`, as the product owner, after all six checks passed.

## Rule order (worked out before reading the plan)

- Over the daily limit and short of funds: `daily_outbound_limit_exceeded`, because CR-2048 rule 6
  reports the daily limit before insufficient funds.
- Over the per-payment maximum and the daily limit: `amount_over_tier_maximum`, because FR-006,
  approved as the product owner, puts the daily limit after the per-payment maximum; rule 6 alone
  places it only before insufficient funds.
- So the new rule sits after `amount_within_tier_maximum` and before `sufficient_funds`. research.md
  Decision 3 matches.

## Design review (`plan.md` and the files beside it)

| # | Check | Line in the plan's files | Confirmed by | Result |
|---|---|---|---|---|
| 1 | Every requirement is covered by a component or step | Project Structure (one line per changed file); data-model.md; `contracts/post-payments.md`; research.md Decision 3 for FR-005 and FR-006 | FR-001 to FR-006 | Pass |
| 2 | It follows the existing rule pattern (`PaymentContext`, `DEFAULT_RULES`, `REJECTION_TITLES`) | research.md Decision 3; Project Structure: `services/payment_rules.py`, "context field, rule, title, order" | `services/payment_rules.py` | Pass |
| 3 | Time comes from the injected clock, in UTC (ADR 0004) | The first research.md Decision 1 used `datetime.now(UTC).date()` in the rule; now `start_of_utc_day(clock.now())`, and data-model.md's `PaymentContext` source uses it | ADR 0004; `clock.py` (`Clock.now()`); `tests/test_conventions.py` | Finding, fixed |
| 4 | No new endpoint, table, or dependency unless a requirement needs one | data-model.md: "No table or column changes"; Technical Context: "no new ones"; contracts: "The request and the existing responses are unchanged"; research.md Decision 2: a query over completed payments, with ledger debits and a `daily_totals` table rejected | `api/payments.py` and `pyproject.toml` need no change; `models.py`: `Payment` has a status, `LedgerEntry` doesn't | Pass |
| 5 | Errors use the existing problem path (ADR 0002) and rejections are audited (ADR 0003) | `contracts/post-payments.md` (the 422 body); Constitution Check II and III | `_rejection` in `api/payments.py`; `payment.rejected` in `services/payment_service.py` | Pass |
| 6 | The testing strategy names where each requirement is tested, without a new dependency | The first plan named the test files but not the FRs they cover; the Testing line now maps them | `pyproject.toml` (pytest only) | Finding, fixed |

**Constitution Check claims**

| Principle | Claim in `plan.md` | Confirmed by | Result |
|---|---|---|---|
| I | limit and total are `int`, named `_minor` | data-model.md fields; ADR 0001 | Pass |
| II | new code and title in `REJECTION_TITLES`; no API change | `contracts/post-payments.md`; `_rejection` in `api/payments.py` | Pass |
| III | the existing `payment.rejected` event | `services/payment_service.py` | Pass |
| IV | `clock.now()` in `submit`; `start_of_utc_day` helper in `clock.py` | The first plan marked IV PASS while research.md used `datetime.now(UTC)`; true after the fix to Decision 1 | Finding, fixed |
| V | `within_daily_outbound_limit` after the tier maximum, before funds | research.md Decision 3; the rule order above | Pass |
| VI | API tests on the seed accounts with `FrozenClock` | the Testing line; `FrozenClock` in `tests/support.py` | Pass |
| No new dependency | none | `pyproject.toml`; `dependency-policy.toml` | Pass |

**Approved:** plan, as the tech lead, after all six checks passed.

## Governance check

- **Approval records:** the two **Approved** lines above, each written after its checklist passed and
  before the next stage started. In our team the product owner approves the spec and the tech lead approves the plan; here I
  played both roles.
- **Traceability:** FR-001 to FR-006 map one to one to CR-2048's rules 1 to 6 (requirements check 1;
  the spec doesn't cite rule numbers); the plan's Testing line names the FRs each test file covers.
- **Conformance:** checked against the constitution and the four ADRs, with the evidence for each design
  check and each Constitution Check claim above.
- **Prompts:** the change request text, the product owner's answer, and repository content only.
