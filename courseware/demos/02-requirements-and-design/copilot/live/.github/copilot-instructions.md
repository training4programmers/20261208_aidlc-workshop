# Cards service: instructions for GitHub Copilot

The Cards service manages the bank's debit cards and decides card authorizations for the card network
gateway. Every change ships through a reviewed pull request linked to a change request.

## Stack and commands

Python 3.11 or later, FastAPI, Pydantic v2, pydantic-settings, SQLAlchemy 2.1 (sync) on SQLite,
pip, pytest, Ruff. Run from the repository root in PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pytest
.venv\Scripts\python -m ruff check
.venv\Scripts\python -m ruff format --check
.venv\Scripts\python scripts/check_dependencies.py
.venv\Scripts\python -m fastapi dev src/cards/main.py
```

## Architecture

- `api/` routers hold no rules; `api/errors.py` builds every error response.
- `services/card_service.py`: `CardService` owns every transaction (authorizations, closing a card).
- `services/authorization_rules.py`: rules are functions over `AuthorizationContext`; `DEFAULT_RULES`
  order decides the decline code; every code has a reason in `DECLINE_REASONS`.
- An authorization decision is always **200**: a decline has `approved: false`, a `decline_code`, and a
  `decline_reason`. Approvals and declines are both stored and audited.
- Decline codes are part of the gateway contract: add codes, never rename them.

## Rules that every change follows (docs/adr/)

- Money is an `int` in minor units (ADR 0001).
- Errors are problem details: 400, 404, 409 for state conflicts; declines aren't errors (ADR 0002).
- Every state change and decision is audited in the same transaction; details hold identifiers and
  codes, never a card number or token (ADR 0003).
- Time comes only from the injected `Clock`, in UTC (ADR 0004).

## Don't

- Don't add a dependency; every direct dependency must already be approved in `dependency-policy.toml`.
- Don't store, log, or return a full card number or a token. Test data is synthetic.
- Don't change code outside the task you were given.
