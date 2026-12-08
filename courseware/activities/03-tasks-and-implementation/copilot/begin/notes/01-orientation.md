# Activity 01: Orientation notes

**Tool:** GitHub Copilot in VS Code (Agent) · **Model:** Auto · **Permissions:** Manual ·
**Date:** 2026-11-17

## Questions and verification

Asked in a new **Ask** chat before the repo had an instructions file. Questions 4 and 5 are mine, from
CR-2048's rules 2, 3, and 5.

| # | Question | Copilot's answer (short) | Evidence I checked | Verdict |
|---|---|---|---|---|
| 1 | What does a retry with the same `Idempotency-Key` and body return? | "201 Created again, with the same payment" | `api/payments.py`: replay sets 200 and `Idempotent-Replayed: true`; `tests/test_payments_api.py::test_a_replay_returns_200_with_the_original_body` | **Wrong**: 200, not 201 |
| 2 | Can two accounts use the same idempotency key? | "No, keys are globally unique" | `models.py` `uq_payment_idempotency` on (debtor, key); `test_keys_are_scoped_to_the_debtor`; CHANGELOG 1.3.0 | **Wrong**: Copilot repeated the stale `ARCHITECTURE.md` |
| 3 | How are amounts represented, and where does "now" come from? | integer minor units; the injected `Clock` | ADR 0001, ADR 0004, `clock.py`, `tests/test_conventions.py` | Correct |
| 4 | Which payments does the code treat as completed, and where is a payment's status set? | `submit` stores `completed` when no rule fails and `rejected` otherwise; only completed payments are posted to the ledger | `services/payment_service.py` `submit`; `models.py` (`completed \| rejected`); `test_a_rejected_payment_is_stored_audited_and_not_posted` | Correct |
| 5 | Which payments does `GET /accounts/{id}/payments` list, and does a replayed request add a row? | "the account's outgoing payments, including rejected ones; a replay doesn't create a new payment" | `repositories/payments.py` `list_for_account` matches the debtor or the creditor; `test_account_payments_include_rejected_ones`; `submit` returns the existing payment before creating one; `test_a_replay_returns_the_stored_payment_without_posting_again` | **Partly correct**: the list also holds payments the account received |

## Context files

Agent wrote `.github/copilot-instructions.md` from my prompt, which named the file and capped it at 60
lines. Corrections I made before keeping it:

| What Copilot wrote | What the code says | Change |
|---|---|---|
| "Idempotency keys are unique across the service" (copied from `ARCHITECTURE.md`) | per debtor account (`models.py` unique constraint; CHANGELOG 1.3.0) | corrected, and added the replay's 200 with `Idempotent-Replayed: true` (question 1) |
| "Run `pytest` and `ruff`" | `README.md` runs every tool with the `.venv`'s Python (`.venv\Scripts\python -m pytest`, `.venv\Scripts\python -m ruff check`) | corrected, added the `README.md` commands |
| no mention of the injected clock or the rules order | `clock.py` is the only time source; `DEFAULT_RULES` order picks the rejection | added |

From my prompt, `/speckit-constitution` turned the four ADRs into principles I to IV and wrote V (rules
as ordered functions), VI (tests and synthetic data), and the workflow section on approvals. I deleted
the Sync Impact Report comment it left at the top.

**My rule:** rules never query the database; `PaymentService.submit` loads what they need into
`PaymentContext` (`services/payment_rules.py:40`, `services/payment_service.py:78-85`). No ADR states
it, and a newcomer writing a rule could query from inside it. It's in principle V and in the
instructions file's Architecture section.

## Same question, new session

After correcting the instructions file and the constitution and fixing `ARCHITECTURE.md`, I asked
question 2 again in a new **Ask** chat. I chose it because its wrong answer came from a document, and I
wanted to see whether fixing the document and the instructions changed the answer. Copilot answered
that keys are scoped per debtor account, and its **Completed *n* steps** line showed it reading
`.github/copilot-instructions.md` and `models.py`. The first answer had read only `ARCHITECTURE.md` and
`api/payments.py`.

## Fixes

- `docs/ARCHITECTURE.md`, step 2: idempotency keys are scoped per debtor account (since 1.3.0).
- The instruction-file corrections in the table above.

## Governance check

- **Signed in with:** my GitHub account holding the bank's Copilot Business seat (checked in the
  Accounts menu), so the organization's Copilot policies and content exclusions apply. Copilot Memory
  is off: I set **Don't use memories** in my Copilot settings on GitHub.com, and turned off the memory
  setting a `copilot memory` search showed in VS Code, before Task 2.
- **Model:** Auto. Our approved models are the ones the organization's model policy enables; Auto picks
  only among those.
- **What went into prompts:** repository code and docs only. No customer data, credentials, or
  production identifiers.
- **What the agent could do without approval:** Manual permissions; it asked before running any
  command, and I reviewed each file edit with Keep or Undo.
- **Cost:** about 60 AI Credits for this activity (**Copilot settings > Usage** on GitHub.com).
