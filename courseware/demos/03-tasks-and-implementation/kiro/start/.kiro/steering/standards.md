---
inclusion: always
---

# Standards every change must follow

These are the accepted architecture decisions. A requirement, design, or task that conflicts with one
is wrong; say so instead of working around it.

- **Money** is an `int` in minor units; names end in `_minor`.
  #[[file:docs/adr/0001-money-in-integer-minor-units.md]]
- **Errors** are problem details built in `api/errors.py`: 400, 404, and 409 for state conflicts. A
  declined authorization is a 200 response, not an error.
  #[[file:docs/adr/0002-problem-details-for-errors.md]]
- **Audit** every state change and every decision with `audit.record` in the same transaction; details
  hold identifiers and codes (such as a decline code), never a card number or token.
  #[[file:docs/adr/0003-audit-every-state-change.md]]
- **Time** comes only from the injected `Clock`, in UTC. #[[file:docs/adr/0004-injected-utc-clock.md]]

Also:

- Test data is synthetic, and no number in code or tests may be a valid card number.
- Change files only with the file-editing tools, so each change can be reviewed; never write files
  with shell commands.
