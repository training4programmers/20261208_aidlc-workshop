# Activity 01: Orientation notes

**Tool:** Kiro 1.4 · **Model:** Auto · **Mode:** Supervised · **Date:** 2026-11-17

## Questions and verification

Asked in a new chat session before the repo had any steering files. Questions 4 and 5 are mine, from
CR-2048's rules 2, 3, and 5.

| # | Question | Kiro's answer (short) | Evidence I checked | Verdict |
|---|---|---|---|---|
| 1 | What does a retry with the same `Idempotency-Key` and body return? | "201 with the same payment" | `api/payments.py`: replay sets 200 and `Idempotent-Replayed: true`; `tests/test_payments_api.py::test_a_replay_returns_200_with_the_original_body` | **Wrong**: 200, not 201 |
| 2 | Can two accounts use the same idempotency key? | "No, keys are unique across the service" | `models.py` `uq_payment_idempotency` on (debtor, key); `test_keys_are_scoped_to_the_debtor`; CHANGELOG 1.3.0 | **Wrong**: Kiro repeated the stale `ARCHITECTURE.md` |
| 3 | How are amounts represented, and where does "now" come from? | integer minor units; the injected `Clock` | ADR 0001, ADR 0004, `clock.py`, `tests/test_conventions.py` | Correct |
| 4 | Which payments does the code treat as completed, and where is a payment's status set? | `submit` stores `completed` when no rule fails and `rejected` otherwise; only completed payments are posted to the ledger | `services/payment_service.py` `submit`; `models.py` (`completed \| rejected`); `test_a_rejected_payment_is_stored_audited_and_not_posted` | Correct |
| 5 | Which payments does `GET /accounts/{id}/payments` list, and does a replayed request add a row? | "the payments the account sent, completed and rejected; a replay returns the stored payment and adds no row" | `repositories/payments.py` `list_for_account` matches the debtor or the creditor; `test_account_payments_include_rejected_ones`; `submit` returns the existing payment before creating one; `test_a_replay_returns_the_stored_payment_without_posting_again` | **Partly correct**: the list also holds payments the account received |

## Context files

Kiro's **Generate Steering Docs** wrote `product.md`, `tech.md`, and `structure.md`. Corrections I made
before accepting them:

| File | What Kiro wrote | What the code says | Change |
|---|---|---|---|
| `product.md` | "Idempotency keys are unique across the service" (copied from `ARCHITECTURE.md`) | per debtor account (`models.py` unique constraint; CHANGELOG 1.3.0) | corrected, and added the replay's 200 with `Idempotent-Replayed: true` (question 1) |
| `tech.md` | "Run tests with `pytest`" | `README.md` runs every tool with the `.venv`'s Python (`.venv\Scripts\python -m pytest`) | corrected, added the other `README.md` commands |
| `structure.md` | no mention of `clock.py` or the rules order | `clock.py` is the only time source; `DEFAULT_RULES` order picks the rejection | added |

**Checked or not:** `tests/test_conventions.py` fails on a float or `Decimal` in `src/` (ADR 0001) and
on reading the time outside `clock.py` (ADR 0004), and `scripts/check_dependencies.py` fails on an
unapproved dependency. ADR 0002 (problem details), ADR 0003 (audit every state change), the `_minor`
names, and the synthetic-data rule rest on the steering file and on review.

I added `standards.md`, which points at the four ADRs with `#[[file:…]]` instead of copying them.

**My rule:** rules never query the database; `PaymentService.submit` loads what they need into
`PaymentContext` (`services/payment_rules.py:40`, `services/payment_service.py:78-85`). No ADR states
it, and a newcomer writing a rule could query from inside it. I added it to `structure.md`.

## Same question, new session

After correcting the steering and fixing `ARCHITECTURE.md`, I asked question 2 again in a new session.
I chose it because its wrong answer came from a document, and I wanted to see whether fixing the
document and the steering changed the answer. Kiro answered that keys are scoped per debtor account and
cited `product.md` and `models.py`; the first session had cited only `ARCHITECTURE.md`.

## Fixes

- `docs/ARCHITECTURE.md`, step 2: idempotency keys are scoped per debtor account (since 1.3.0).
- The steering corrections in the table above.

## Governance check

- **Signed in with:** the bank's identity provider (IAM Identity Center), so the organization's Kiro
  settings apply: content isn't used for service improvement. Memory is at **Don't use**, the default.
- **Model:** Auto. Our approved-model list is Claude Sonnet-class and Opus-class models, and Auto is on
  it too; to keep processing on named models, an admin leaves Auto off the list, so I'll ask ours
  whether it should stay.
- **What went into prompts:** repository code and docs only. No customer data, credentials, or
  production identifiers.
- **What the agent could do without approval:** Supervised mode; it paused after each turn that edited
  files so I could accept or reject the changes, and ran no commands.
- **Cost:** about 40 credits for this activity (Kiro's usage panel).
