---
inclusion: always
---

# Project structure

```
src/cards/
  main.py            create_app(settings, clock)
  config.py          Settings (CARDS_* environment variables), CardTierPolicy, blocked merchant categories
  clock.py           Clock protocol and SystemClock: the only place that reads the current time
  db.py, models.py   tables; UTCDateTime stores and returns aware UTC
  api/               routers (cards.py, audit_events.py), dependencies, problem+json errors
  services/          authorization_rules.py (rules as functions, DEFAULT_RULES order, DECLINE_REASONS)
                     card_service.py (CardService owns every transaction)
  repositories/      queries only; never commit
  audit.py, seed.py
tests/
  conftest.py, support.py (FrozenClock, authorization_body), test_conventions.py
docs/
  ARCHITECTURE.md, adr/
```

- A new decline reason is a rule function in `authorization_rules.py`, placed in `DEFAULT_RULES`, with
  a reason in `DECLINE_REASONS`.
- A new card state change is a `CardService` method that raises `CardStateConflict` (409) when the
  card's current state doesn't allow it, and records an audit event.
