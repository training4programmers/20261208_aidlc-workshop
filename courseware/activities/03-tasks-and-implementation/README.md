# Activity 03: Tasks and Implementation

## Objective

Break the approved design for change request ([CR](#glossary)) CR-2048 into a short list of reviewable tasks, approve the list, and
implement it one task at a time, reading each change and checking the tests before the next task.
Finish by breaking one CR-2048 rule on purpose to check that the tests notice. The task log goes in
`notes/03-implementation-log.md`.

## Prerequisites

- Activity 01's setup: your tool signed in, Supervised mode (Kiro) or Manual permissions (Copilot).
- Reading: Module 03's [Implementing One Task at a Time](../../docs/module-03-implementation-and-testing/02-implementing-one-task-at-a-time.md)
  and [Generating and Judging Tests](../../docs/module-03-implementation-and-testing/03-generating-and-judging-tests.md).

## Skills Practiced

- Capping a generated task list, and planning each task so the suite still passes after it
- Running one task at a time and reviewing each change
- Steering the assistant back to the design when it drifts
- Checking a change for new dependencies
- Judging tests by breaking the code on purpose

## The task-list checklist

| # | Check |
|---|---|
| 1 | At most five tasks, in dependency order |
| 2 | Each task is one reviewable change and names its files |
| 3 | Each task cites the requirements it implements, and together they cover all of them |
| 4 | Tests are inside the tasks that need them, not a separate phase at the end |
| 5 | No setup or polish tasks, and no new dependency |

## The diff checklist

Rule numbers are CR-2048's ([the change request](../02-requirements-and-design/README.md#the-change-request)).

| # | Check |
|---|---|
| 1 | The limits live in `TierPolicy`, with the defaults from rule 1 |
| 2 | The day's bounds come from `self._clock`, not the system time, as architecture decision record ([ADR](#glossary)) 0004 requires |
| 3 | Only completed payments the debtor sent that Coordinated Universal Time ([UTC](#glossary)) day count (rules 2 and 3) |
| 4 | The idempotency lookup still runs before the limit (rule 5) |
| 5 | The 422 detail states what remains; the rejection is stored and audited (rule 4) |
| 6 | The limit runs after the per-payment maximum, before the funds check (rule 6) |

## The loop, for every task

1. Start one task (never all of them at once).
2. Read every change against the diff checklist before you accept it. Reject or steer anything
   outside the task or against the design. A change to `pyproject.toml` or `requirements.txt` adds a
   dependency: reject it.
3. When the assistant asks to run the tests, approve `.venv\Scripts\python -m pytest` and read the
   result: the suite passes after every task.
4. Add a row to your log: what the assistant changed, the checks its diff passed and anything you
   changed, and the test result.

## Choose your track

| Track | Instructions | One good answer |
|---|---|---|
| Kiro | [README-kiro.md](README-kiro.md) | [kiro/solution/](kiro/solution/) |
| GitHub Copilot + Spec Kit | [README-copilot.md](README-copilot.md) | [copilot/solution/](copilot/solution/) |

## Requirements

- [ ] A task list that passes all five checks, with an **Approved** line in your log.
- [ ] Each task reviewed before the next started, with the tests passing after each one.
- [ ] No change you accepted touches `pyproject.toml` or `requirements.txt`.
- [ ] Your log records the rule you broke, the tests you predicted would fail, and those that did.
- [ ] `notes/03-implementation-log.md` ends with a **Governance check**.

## Reference

- Concepts: [Module 03: Implementation and Testing](../../docs/module-03-implementation-and-testing/)
  (especially [Breaking a Design into Tasks](../../docs/module-03-implementation-and-testing/01-breaking-a-design-into-tasks.md)
  and [Governance](../../docs/module-03-implementation-and-testing/04-governance-generated-code-and-dependencies.md))
- Worked example: [Demo 03](../../demos/03-tasks-and-implementation/)
- Slides: [Implementation and Testing](../../slides/md/03-Implementation-and-Testing-Slides.md)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **UTC** (Coordinated Universal Time): the world's reference time, with no time-zone offset and no daylight saving time.
