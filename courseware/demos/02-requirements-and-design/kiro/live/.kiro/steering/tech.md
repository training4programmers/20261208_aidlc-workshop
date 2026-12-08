---
inclusion: always
---

# Tech stack

- Python 3.11 or later, FastAPI, Pydantic v2 and pydantic-settings, SQLAlchemy 2.1 (sync ORM) on
  SQLite.
- pip installs the packages pinned in `requirements.txt` into the project's `.venv`.
- pytest (FastAPI `TestClient`, in-memory SQLite, `FrozenClock`); Ruff for lint and format.
- CI runs Ruff, the format check, pytest, and the approved-dependency check on every pull request.

## Commands

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pytest
.venv\Scripts\python -m ruff check
.venv\Scripts\python -m ruff format --check
.venv\Scripts\python scripts/check_dependencies.py
.venv\Scripts\python -m fastapi dev src/cards/main.py
```

## Dependencies

Do not add a dependency; every direct dependency must already be approved in
`dependency-policy.toml`. Property-style tests use `pytest.mark.parametrize`.
