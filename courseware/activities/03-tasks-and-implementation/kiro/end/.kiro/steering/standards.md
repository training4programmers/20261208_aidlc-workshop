---
inclusion: always
---

# Standards every change must follow

These are the accepted architecture decisions. A requirement, design, or task that conflicts with one
is wrong; say so instead of working around it.

- **Money** is an `int` in minor units everywhere; names end in `_minor`. No float or decimal type.
  #[[file:docs/adr/0001-money-in-integer-minor-units.md]]
- **Errors** are problem details built only in `api/errors.py`: 400 malformed, 404 unknown, 409
  idempotency conflict, 422 rule rejection (stored as `rejected`, with `payment_id`). A new rejection is
  a new code with a title in `REJECTION_TITLES`; the API needs no change.
  #[[file:docs/adr/0002-problem-details-for-errors.md]]
- **Audit** every state change, including rejections, with `audit.record` in the same transaction, from
  the service layer. #[[file:docs/adr/0003-audit-every-state-change.md]]
- **Time** comes only from the injected `Clock`; every datetime is aware UTC. Never call
  `datetime.now()`, `utcnow()`, `date.today()`, or `time.time()` outside `clock.py`.
  #[[file:docs/adr/0004-injected-utc-clock.md]]

Also:

- Test data is synthetic. Never put real customer names, account numbers, or other production data in
  code, tests, fixtures, or prompts.
- Keep changes small and inside the approved spec. Don't refactor unrelated code.
- Change files only with the file-editing tools, so each change can be reviewed; never write files with
  shell commands.
