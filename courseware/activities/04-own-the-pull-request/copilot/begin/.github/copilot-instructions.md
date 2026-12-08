# Payments service: instructions for GitHub Copilot

The Payments service moves money between the bank's customer accounts: an idempotent payments API, a
double-entry ledger, per-tier payment rules, and an audit trail. It runs in a regulated environment;
every change ships through a reviewed pull request linked to a change request.

## Stack and commands

Python 3.11 or later, FastAPI, Pydantic v2, pydantic-settings, SQLAlchemy 2.1 (sync) on SQLite,
pip, pytest, Ruff (line length 100). Run from the repository root in PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pytest
.venv\Scripts\python -m ruff check
.venv\Scripts\python -m ruff format --check
.venv\Scripts\python scripts/check_dependencies.py
.venv\Scripts\python -m fastapi dev src/payments/main.py
```

## Architecture

- `api/` routers hold no rules; `api/errors.py` builds every error response.
- `services/payment_service.py`: `PaymentService.submit` owns the transaction: idempotency lookup, then
  rules, then the payment, the ledger posting, and the audit event, then commit.
- `services/payment_rules.py`: each rule is a function over `PaymentContext`; `DEFAULT_RULES` order
  decides which rejection a caller sees; every code has a title in `REJECTION_TITLES`. Rules never query
  the database: `submit` loads what they need into the context.
- `repositories/` hold queries and never commit.
- Idempotency keys are scoped per debtor account. A replay returns the stored result (200 with
  `Idempotent-Replayed: true`, or the same 422 problem for a stored rejection); the same key with a
  different body is a 409.

## Rules that every change follows (docs/adr/)

- Money is an `int` in minor units; names end in `_minor`; no float or decimal type (ADR 0001).
- Errors are problem details: 400 malformed, 404 unknown, 409 idempotency conflict, 422 rule rejection
  stored as `rejected` (ADR 0002).
- Every state change, including a rejection, is audited with `audit.record` in the same transaction
  (ADR 0003).
- Time comes only from the injected `Clock`, in UTC; never call `datetime.now()`, `utcnow()`,
  `date.today()`, or `time.time()` outside `clock.py` (ADR 0004).

## Don't

- Don't add a dependency: every direct dependency must already be approved in `dependency-policy.toml`.
  Write property-style tests with `pytest.mark.parametrize`.
- Don't use real customer data in code, tests, or examples; use the synthetic accounts in `seed.py`.
- Don't change code outside the task you were given.
