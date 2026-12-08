---
inclusion: always
---

# Product

The Payments service moves money between the bank's customer accounts. Branch and online channels
call it through the API gateway to submit a payment from a debtor account to a creditor account.

- Every payment is checked against the account rules in a fixed order; the first rule that fails
  rejects it. Rejected payments are stored and audited, never silently dropped.
- A completed payment is posted to a double-entry ledger: one debit and one credit. Balances are
  derived from the ledger.
- `POST /payments` is idempotent per debtor account through the `Idempotency-Key` header. A replay
  returns the stored result (200 with `Idempotent-Replayed: true`); the same key with a different body
  is a 409.
- Every state change is audited with the actor from the `X-Actor` header.
- Account tiers (`standard`, `premium`, `business`) set the limits in `TierPolicy`.

The service runs in a regulated environment: internal audit and the regulator rely on the audit
trail, and every change ships through a reviewed pull request linked to a change request.
