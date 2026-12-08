# Automated Checks with GitHub Actions

## Introduction

Self-review and AI review both depend on someone's attention on the day. A workflow in GitHub Actions runs the same checks on every pull request and every push to `main`, in a clean environment, for every author. Both lab apps ship with one, `.github/workflows/ci.yml`, and it runs the same checks the README lists for local use.

The Cards service in the demos carries the same workflow. The lab folders stay on your machine, so no workflow runs in Activities 01 to 04; [Activity 04](../../activities/04-own-the-pull-request/) runs the tests locally instead. CI runs for real only in the bonus [Activity 05](../../activities/05-open-a-real-pull-request/), where you push your change to your own GitHub repository and read the check on the pull request.

---

## The Workflow, Step by Step

The top of the file decides when the workflow runs and what it may do:

```yaml
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
```

It runs on every pull request and on every push to `main`. The token the workflow receives can read the repository's contents and nothing else. The `concurrency` block cancels a run that's still in progress when you push again to the same branch, so the result on the pull request always belongs to the latest commit.

One job, `checks`, runs on `ubuntu-latest` with a 15-minute timeout:

```yaml
    steps:
      - uses: actions/checkout@v7.0.1
      - uses: actions/setup-python@v7.1.0
        with:
          python-version: "3.11"
      - name: Install
        run: python -m pip install -r requirements.txt
      - name: Lint
        run: python -m ruff check
      - name: Format
        run: python -m ruff format --check
      - name: Tests
        run: python -m pytest
      - name: Approved dependencies
        run: python scripts/check_dependencies.py
```

| Step | What it does | What it catches in an AI-assisted change |
|---|---|---|
| `actions/checkout@v7.0.1` | Checks out the code under test | Nothing by itself |
| `actions/setup-python@v7.1.0` | Installs Python 3.11, the oldest version the apps declare | Nothing by itself |
| Install | Installs the pinned versions from `requirements.txt` | A pin that doesn't exist or won't install on Python 3.11; a package the code imports that `requirements.txt` doesn't pin then fails the tests |
| Lint | Runs the Ruff rules selected in `pyproject.toml` (pyflakes, import order, bugbear, pyupgrade, and others) | Unused imports and variables left behind by an abandoned approach, imports out of order, risky patterns |
| Format | Fails if any file differs from Ruff's formatting | Formatting drift from hand edits or from an assistant that didn't run the formatter |
| Tests | Runs the whole suite, including `tests/test_conventions.py` | Broken behavior, and code that breaks an ADR the convention tests check |
| Approved dependencies | Fails if a direct dependency in `pyproject.toml` has no entry in `dependency-policy.toml` | A package the assistant added because it seemed helpful |

---

## What the Checks Catch in AI-Assisted Changes

Three kinds of failure come up often with assistant-written code.

**Formatting drift.** Suppose that after the local checks pass, the author re-wraps a long line in `tests/test_daily_limit.py` by hand and pushes without running them again. The first CI run fails `ruff format --check` on that file: the code is correct, but the check fails until `.venv\Scripts\python -m ruff format` rewraps the line.

**Convention tests.** In task 2, Kiro's first version of the repository query read the time with `datetime.now(UTC)`. The author rejected the hunk in review. Had it been kept, the convention test for ADR 0004 would have failed:

```text
FAILED tests/test_conventions.py::test_only_the_clock_reads_the_current_time
# illustrative: the assertion lists repositories/payments.py as an offender
```

The same file fails any amount held in a `float` or a `Decimal` (ADR 0001).

**Unapproved dependencies.** In a trial run on CR-2048 without limits in the prompt, Kiro's task list included "Set up property-based testing with Hypothesis". If the package had been added, the last step would have failed with output in this shape:

```text
Direct dependencies without an approval in dependency-policy.toml:
  - hypothesis (license: MPL-2.0)
Remove the dependency, or record its approval in dependency-policy.toml.
```

The policy file accepts a short list of licenses without legal review, and MPL-2.0 isn't on it, so the output also tells the reviewer that approving the package would need a legal review as well as an architecture review board decision.

A green run says the code is formatted, lint-clean, consistent with its tests and the mechanical ADR rules, and free of unapproved packages. Whether the change does what CR-2048 asks is still the job of your review and the reviewer's.

---

## Reading a Failed Check and Fixing It

When a check fails on the pull request, open the failed run from the pull request's checks, find the step that failed, and read its log from the first error. Then reproduce it locally with the same command, fix the cause, and push:

```powershell
.venv\Scripts\python -m ruff format --check
# lists tests/test_daily_limit.py as a file it would reformat
.venv\Scripts\python -m ruff format
git add tests/test_daily_limit.py
git commit -m "Format test_daily_limit.py"
git push
```

The push starts a new run, and the `concurrency` block cancels the old one if it's still going. With the file reformatted, the second run passes every step.

Be careful about asking an assistant to "make CI pass". It can satisfy the request by weakening the check instead of fixing the code: loosening a pattern in `tests/test_conventions.py`, adding a `# noqa` comment, skipping a test, or adding the package to `dependency-policy.toml` with an approval reference nobody issued. Give it the failing output and the constraint ("fix the code; don't change the checks"), and treat any change to `.github/workflows/`, `tests/test_conventions.py`, `dependency-policy.toml`, or the `[tool.ruff]` settings as a finding that needs its own reason in the pull request.

---

## Permissions and Untrusted Input in Workflows

### Least privilege for the workflow token

Every run gets a token, and `permissions` sets what it can do. With `contents: read`, a step that misbehaves (a compromised package during the test run, say) can read the repository and can't push, comment, approve, or change settings. When a job needs more, grant that job the one scope it needs and leave the top-level default at read. This workflow needs no secrets, so it has none; a workflow that does should expose each secret only to the step that uses it.

### Pull request text and data are untrusted

The title, description, branch name, commit messages, comments, and every file in a pull request were written by whoever opened it. A workflow that uses them has two risks.

The first is script injection. Expressions in `${{ }}` are expanded into the script before the shell runs it, so a crafted title becomes part of the command. Pass such values through an environment variable, where the shell treats them as data:

```yaml
# Unsafe: the title becomes part of the script
- run: echo "Checking ${{ github.event.pull_request.title }}"

# Safer: the title arrives as data
- env:
    PR_TITLE: ${{ github.event.pull_request.title }}
  run: echo "Checking $PR_TITLE"
```

The second is prompt injection, if a team adds a step that runs an AI agent over the pull request. That agent reads the diff and the description, so text in either can steer it. Give such a step read-only permissions and no secrets, treat its output as an advisory comment, and never make it a required check.

Two related points hold for any workflow. A pull request from a branch in the same repository runs the workflow file as it exists on that branch, so a pull request can change its own checks, and reviewers should read every change under `.github/workflows/`. Workflows triggered by `pull_request_target` run with the base repository's permissions and secrets, so they shouldn't check out or run the pull request's code.

---

## Required Status Checks and Rulesets

A failing check blocks a merge only if the repository requires it. Repository rulesets (or the older branch protection rules) on `main` can require a pull request before merging, a minimum number of approving reviews, and named status checks that must pass; for these apps, the check is the `checks` job. Rulesets can also block force pushes and branch deletion, and an organization can apply rulesets across many repositories at once.

Enforcing a ruleset on a private repository needs GitHub Pro for a personal account, or Team or Enterprise for an organization. In a team repository an administrator sets them, and a required check turns a green CI run into a condition of merging. The approval requirement is covered in [Governance: Mandatory Review, Prompt Injection, and Permissions](05-governance-review-prompt-injection-and-permissions.md).

---

## Summary

- `ci.yml` runs on every pull request and push to `main`: checkout, setup-python (3.11), `pip install -r requirements.txt`, `ruff check`, `ruff format --check`, `pytest`, and the approved-dependencies check.
- The checks catch the common failures of AI-assisted changes: formatting drift, convention-test violations such as `datetime.now()` outside `clock.py`, unapproved packages, and a pin in `requirements.txt` that doesn't install.
- Read a failure from the failed step's log, reproduce it locally with the same command, fix the code, and push; don't let an assistant weaken a check to make it pass.
- Keep `permissions: contents: read` as the default, grant write scopes per job, and treat pull request text and files as untrusted input in any workflow.
- Rulesets on `main` make passing checks and approving reviews conditions of merging.
