# Activity 04: Own the Pull Request

## Objective

Review your work on change request ([CR](#glossary)) CR-2048 before anyone else does, and write a pull request description you can
defend line by line. Then review a teammate's pull request for CR-2048, with an artificial intelligence ([AI](#glossary)) reviewer as a
second reader, and decide whether it can merge. Finish with a plan for using the method
at work.

## Prerequisites

- Activity 01's setup: your tool signed in, Supervised mode (Kiro) or Manual permissions (Copilot).
- Reading: Module 04's [Accountability and Self-Review](../../docs/module-04-owning-the-pull-request/01-accountability-and-self-review.md)
  and [AI-Assisted Review and Its Limits](../../docs/module-04-owning-the-pull-request/02-ai-assisted-review-and-its-limits.md).

## Skills Practiced

- Reviewing a change you own and explaining every changed file
- Tracing each requirement to the code that implements it and the test that checks it
- Writing a pull request description that discloses AI assistance
- Reviewing a teammate's pull request with AI help: triaging findings, writing comments and a verdict
- Planning where to apply the method next

## The change

CR-2048 changed these files, plus the spec and the notes:

- `src/payments/config.py`
- `src/payments/clock.py`
- `src/payments/repositories/payments.py`
- `src/payments/services/payment_rules.py`
- `src/payments/services/payment_service.py`
- `tests/test_payment_rules.py`
- `tests/test_daily_limit.py` (new)
- `docs/ARCHITECTURE.md`, `README.md`, and `CHANGELOG.md`

## The self-review checklist

Use it for your change and for the teammate's.

| # | Check |
|---|---|
| 1 | The change does what the approved spec says, and nothing else |
| 2 | The edge cases in the spec are tested |
| 3 | Existing tests weren't weakened |
| 4 | The architecture decision records ([ADRs](#glossary)) hold (`tests/test_conventions.py` is part of this) |
| 5 | No new dependency (`pyproject.toml` and `requirements.txt` aren't among the changed files) |
| 6 | No secrets, customer data, or production identifiers |

## The teammate's pull request

A teammate implemented CR-2048 on their own branch, from the service as it was before CR-2048. Your
`end` folder holds their pull request:

- `review/PR-description.md`: its description
- `review/cr-2048.diff`: its diff, as GitHub shows it

Judge it against the approved spec and `docs/adr/`, not against the code in your folder, which holds
a different implementation.

## Triage for every AI finding

| Finding is | Do this |
|---|---|
| Real, and the pull request shouldn't merge with it | A review comment that requests a change |
| Real, but outside CR-2048 | A comment that names a follow-up |
| Wrong | Record why, with the evidence (a requirement, an ADR, the diff) |
| A matter of style | An optional comment, marked as not blocking |

## Choose your track

| Track | Instructions | One good answer |
|---|---|---|
| Kiro | [README-kiro.md](README-kiro.md) | [kiro/solution/](kiro/solution/) |
| GitHub Copilot + Spec Kit | [README-copilot.md](README-copilot.md) | [copilot/solution/](copilot/solution/) |

## Requirements

- [ ] `notes/04-self-review.md`: the six checks with evidence, each requirement traced to code and a
  test, an explain-back row for every changed source and test file, and a **Governance check**.
- [ ] `notes/04-pr-description.md`, following `.github/pull_request_template.md`: CR-2048, the spec
  links, the known limitation, the AI disclosure, and only the boxes you confirmed ticked.
- [ ] `notes/04-pr-review.md`: the AI's findings with verdicts, the problems you found that it missed,
  a review comment for each blocking problem, your verdict (approve or request changes), and a
  **Governance check**.
- [ ] `notes/04-personal-plan.md`: at least three real work items for the next four weeks, and a
  **Governance check**.

## Bonus: open a real pull request

[Activity 05](../05-open-a-real-pull-request/) opens a real pull request for your work in your own
GitHub account, with continuous integration ([CI](#glossary)) running on it: in class if you finish early, or after class.

## Reference

- Concepts: [Module 04: Owning the Pull Request](../../docs/module-04-owning-the-pull-request/)
  (especially [Automated Checks with GitHub Actions](../../docs/module-04-owning-the-pull-request/03-automated-checks-with-github-actions.md),
  [Making the Method Routine](../../docs/module-04-owning-the-pull-request/04-making-the-method-routine.md),
  and [Governance](../../docs/module-04-owning-the-pull-request/05-governance-review-prompt-injection-and-permissions.md))
- Worked example: [Demo 04](../../demos/04-own-the-pull-request/)
- Slides: [Owning the Pull Request](../../slides/md/04-Owning-the-Pull-Request-Slides.md)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **AI** (artificial intelligence): software that does work that normally takes human judgment; here, the models behind Kiro and GitHub Copilot.
- **CI** (continuous integration): running a repository's checks automatically on every push and pull request. In the lab services, `.github/workflows/ci.yml` runs Ruff, the format check, the tests, and the dependency check.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
