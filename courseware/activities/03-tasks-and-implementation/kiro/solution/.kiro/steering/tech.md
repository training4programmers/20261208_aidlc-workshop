---
inclusion: always
---

# Tech stack

- Python 3.11 or later, FastAPI, Pydantic v2 and pydantic-settings, SQLAlchemy 2.1 (sync ORM) on
  SQLite.
- pip installs the packages pinned in `requirements.txt` into the project's `.venv`; the service
  itself isn't installed (pytest finds it in `src/`).
- pytest for tests (FastAPI `TestClient`, in-memory SQLite, `FrozenClock`); Ruff for lint and format
  (line length 100).
- CI (`.github/workflows/ci.yml`) runs Ruff, the format check, pytest, and the approved-dependency
  check on every pull request.

## Commands

Run from the repository root in PowerShell:

```powershell
py -m venv .venv                                           # create the environment (once)
.venv\Scripts\python -m pip install -r requirements.txt    # install the pinned packages (once)
.venv\Scripts\python -m pytest                             # all tests
.venv\Scripts\python -m pytest tests/test_payments_api.py  # one file
.venv\Scripts\python -m ruff check                         # lint
.venv\Scripts\python -m ruff format --check                # format check
.venv\Scripts\python scripts/check_dependencies.py         # every direct dependency must be approved
.venv\Scripts\python -m fastapi dev src/payments/main.py   # run locally on http://127.0.0.1:8000
```

## Dependencies

Do not add a dependency. Every direct dependency must already be approved in
`dependency-policy.toml`; a new one needs an architecture review reference first. Property-style tests
use `pytest.mark.parametrize`, not a property-testing library.
