---
inclusion: always
---

# Product

The Cards service manages the bank's debit cards and decides card authorizations. The card network
gateway calls it for every purchase and needs an answer within its timeout; the servicing app calls it
to change a card's status.

- An authorization is approved or declined by rules in a fixed order; the first decline wins.
- A decline is a normal outcome: **200** with `approved: false`, a `decline_code`, and a
  `decline_reason`. Approvals and declines are both stored and audited.
- Decline codes are part of the gateway contract: add codes, never rename them.
- The service never stores or returns a full card number: a card has a vault token (never returned)
  and the last four digits.
- Card tiers (`classic`, `gold`, `corporate`) set the single-authorization cap in `CardTierPolicy`.

Fraud operations and internal audit rely on the audit trail; every change ships through a reviewed
pull request linked to a change request.
