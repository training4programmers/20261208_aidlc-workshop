# Activity 02: Spec review

**Change request:** CR-2048 · **Spec:** `.kiro/specs/daily-transfer-limit/` ·
**Tool:** Kiro (Requirements-First feature spec) · **Model:** Auto

## Boundary cases (listed before reading the draft)

| # | Rule | Case | A test asserts | Criterion |
|---|---|---|---|---|
| 1 | 2 | Today's total plus the payment equals the limit | Completed | 2.2 |
| 2 | 2 | One minor unit over the limit | Rejected, `daily_outbound_limit_exceeded` | 2.1 |
| 3 | 2 | The first payment of a new day, after the limit was reached the day before | Completed | 2.3 (added) |
| 4 | 2, 4 | A payment when the limit is already used up | Rejected; the detail says 0.00 remains | 2.1, 4.2 |
| 5 | 3 | A payment rejected earlier today | Not counted in the total | 3.2 |
| 6 | 3 | A payment the account received today | Not counted in the total | 3.2 |
| 7 | 5 | A replay of a completed payment after the limit is reached | The original result | 5.1 |

## Requirements review

| # | Check | Result |
|---|---|---|
| 1 | Every business rule in CR-2048 maps to at least one requirement | Rules 1 to 6 map to Requirements 1 to 6 |
| 2 | Each requirement is testable: one condition, one observable outcome | The draft's 1.2 said "THE Payments_Service SHALL allow operations to change the limits"; rewritten to name the `PAYMENTS_TIERS` setting and when the new values apply |
| 3 | Boundaries are explicit: equal to the limit, the start of a new day | Case 3 had no criterion; added 2.3 once the day was answered |
| 4 | Nothing outside the change request's scope | The draft's 4.4 asked for a warning log line on each rejection; CR-2048 doesn't ask for one, so removed |
| 5 | Open questions are answered by the product owner, not assumed | Kiro listed "what counts as a day" at the end of the draft; the product owner's answer is in the glossary with its source, and 2.3, 3.1, and 4.2 use it |
| 6 | Terms are defined once and used the same way throughout | The draft said both "daily total" and Outbound_Total; changed to Outbound_Total. The glossary defines Debtor_Account, Daily_Limit, UTC_Day, and Outbound_Total |

**Approved:** requirements, as the product owner, after all six checks passed.

## Rule order (worked out before reading the design)

- Over the daily limit and short of funds: `daily_outbound_limit_exceeded`, because CR-2048 rule 6
  reports the daily limit before insufficient funds.
- Over the per-payment maximum and the daily limit: `amount_over_tier_maximum`, because Requirement
  6.1, approved as the product owner, puts the daily limit after the per-payment maximum; rule 6 alone
  places it only before insufficient funds.
- So the new rule sits after `amount_within_tier_maximum` and before `sufficient_funds`. The design's
  `DEFAULT_RULES` row matches.

## Design review

| # | Check | Line in `design.md` | Confirmed by | Result |
|---|---|---|---|---|
| 1 | Every requirement is covered by a component or step | Architecture steps and Components rows cite Req 1 to 6 | `requirements.md` | Pass |
| 2 | It follows the existing rule pattern (`PaymentContext`, `DEFAULT_RULES`, `REJECTION_TITLES`) | Components rows for `PaymentContext`, `within_daily_outbound_limit`, `REJECTION_TITLES`, `DEFAULT_RULES` | `services/payment_rules.py` | Pass |
| 3 | Time comes from the injected clock, in UTC (ADR 0004) | The draft's rule computed "today" with `datetime.now(UTC).date()`; now Architecture step 3 and the `clock.start_of_utc_day` row | ADR 0004; `clock.py` (`Clock.now()`); `tests/test_conventions.py` (`test_only_the_clock_reads_the_current_time`) | Finding, fixed |
| 4 | No new endpoint, table, or dependency unless a requirement needs one | Overview; Data Models: "No table or column changes", and the total comes from `payments`, not the ledger, "because only payments carry their status"; Conformance: "No new dependency" | `api/payments.py` and `pyproject.toml` need no change; `models.py`: `Payment` has a status, `LedgerEntry` doesn't | Pass |
| 5 | Errors use the existing problem path (ADR 0002) and rejections are audited (ADR 0003) | Error Handling; the Conformance lines for ADR 0002 and ADR 0003 | `_rejection` in `api/payments.py` (422, title from `REJECTION_TITLES`); `payment.rejected` in `services/payment_service.py` | Pass |
| 6 | The testing strategy names where each requirement is tested, without a new dependency | The draft named no test for Requirement 5; now "a replay after the limit" in `tests/test_daily_limit.py` | `pyproject.toml` (pytest only) | Finding, fixed |

Steer for check 3: "Design check 3 fails: ADR 0004 and `standards.md` allow no `datetime.now()` outside
`clock.py`. Take the time from `clock.now()` in `PaymentService.submit`, with any day arithmetic in
`clock.py`. Change nothing else in design.md."

**Approved:** design, as the tech lead, after all six checks passed.

## Governance check

- **Approval records:** the two **Approved** lines above, each written after its checklist passed and
  before the next stage started. In our team the product owner approves requirements and the tech lead approves the design; here I
  played both roles.
- **Traceability:** Requirements 1 to 6 map one to one to CR-2048's rules 1 to 6 (requirements check 1;
  the requirements don't cite rule numbers); the design cites requirement numbers.
- **Conformance:** checked against all four ADRs and `.kiro/steering/standards.md`, with the evidence
  for each design check above.
- **Prompts:** the change request text, the product owner's answer, and repository content only.
