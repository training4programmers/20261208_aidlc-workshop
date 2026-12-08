---
inclusion: always
---

# Project structure

```
src/payments/
  main.py            create_app(settings, clock): wiring, lifespan (create tables, seed)
  config.py          Settings (PAYMENTS_* environment variables) and TierPolicy
  clock.py           Clock protocol and SystemClock: the only place that reads the current time
  db.py, models.py   engine, session factory, tables; UTCDateTime stores and returns aware UTC
  api/               routers, dependencies, problem+json error mapping (errors.py)
  services/          payment_rules.py (rules as functions, DEFAULT_RULES order) and
                     payment_service.py (PaymentService.submit owns the transaction)
  repositories/      queries only; never commit
  domain/            money formatting and the service errors
  audit.py           audit.record adds an event in the caller's transaction
  seed.py            synthetic accounts for local runs and tests
tests/
  conftest.py        fixtures: settings (in-memory SQLite), clock (FrozenClock), client, service
  support.py         FrozenClock and payment_body()
  test_conventions.py  mechanical checks of the ADRs
docs/
  ARCHITECTURE.md    the request flow, rules table, data model
  adr/               the decisions every change must follow
```

- Routers hold no rules; services own transactions; repositories hold no rules and never commit.
- A new business rule is a function in `services/payment_rules.py`, added to `DEFAULT_RULES` at the
  position that decides which rejection a caller sees, with a title in `REJECTION_TITLES`.
- Anything a rule needs is loaded into `PaymentContext` by `PaymentService.submit`; rules never query
  the database.
