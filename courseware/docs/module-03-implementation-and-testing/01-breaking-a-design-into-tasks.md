# Breaking a Design into Tasks

## Introduction

The tasks stage turns an approved design into an ordered list of changes, each small enough to review and test before the next one starts. The task list is the last artifact you approve before the assistant edits code, and it sets the size of every diff you'll read during implementation.

In [Demo 03](../../demos/03-tasks-and-implementation/) the instructor generates and trims the task list for CR-311 (freeze and unfreeze a card) in Kiro and in Copilot with Spec Kit. In [Activity 03](../../activities/03-tasks-and-implementation/) you do the same for CR-2048, the daily outbound transfer limit, on the Payments service.

---

## What a Good Task Looks Like

A task is one change you could review, test, and commit on its own. Five properties make it that:

- **One reviewable change.** It has one purpose and produces a diff you can read in about ten minutes, and the whole suite passes when it's done, so the task also updates any existing test its change breaks.
- **Ordered by dependency.** A task builds only on the tasks above it: the query before the service that calls it, the setting before the rule that reads it.
- **Tests inside the task.** The task that adds the daily-limit rule also adds the rule's tests, so it isn't done until those tests pass. A separate testing task at the end leaves several commits of untested code, and a reviewer can't tell which test covers which change.
- **Cites requirements.** Each task names the acceptance criteria or functional requirements it implements, and together the tasks cover all of them. This is the trace a reviewer, or an auditor, follows from a line of code back to an approved requirement.
- **Names files.** The file list is what you compare the diff against. An edit to a file the task doesn't name is a reason to stop and ask why.

For CR-2048 that gives five tasks, in this order (the file column leaves out tests):

```text
1. The limit in TierPolicy, with defaults                  config.py
2. The debtor's completed outbound total for a UTC day     clock.py, repositories/payments.py
3. PaymentService.submit loads the total into the context  payment_rules.py, payment_service.py
4. The rule, its title, its place, and its tests           payment_rules.py
5. Docs                                                    ARCHITECTURE.md, README.md, CHANGELOG.md
```

The rule's tests and the API tests arrive in task 4, the first task in which a request can reach the new behavior. The suite passes after every task: 42 tests after each of the first three, 53 after tasks 4 and 5.

---

## What Generated Task Lists Get Wrong on an Existing Repo

On a brownfield repository (an existing codebase with its own build, tests, and conventions), a task list generated without limits in the prompt usually needs trimming. In trial runs on CR-2048 without them, Kiro's first draft had 9 tasks and Spec Kit's had 14 in five phases, for a change that touches five source files.

Watch for these:

- **Setup and polish phases.** Spec Kit's tasks skill starts with a Setup phase (project initialization) and ends with a Polish phase. In a repo that already has Ruff, pytest, and CI, a task like "configure linting" changes files nobody asked to change.
- **A task per test.** Test tasks listed separately, often after all the code, so the code tasks are committed without tests.
- **A property-testing library.** Kiro's generated tasks often include property-based tests, and in Python that usually means Hypothesis. Kiro's uncapped CR-2048 draft included "Set up property-based testing with Hypothesis": a new dependency nobody approved (see [Governance: Generated Code and Dependencies](04-governance-generated-code-and-dependencies.md)).
- **Optional or missing tests.** Kiro can mark test sub-tasks with `*`, which its notes describe as optional and skippable for a faster MVP. Spec Kit's tasks skill generates test tasks only when the spec or the user asks for them.
- **Too many tasks.** Each task costs a review and a commit, and fourteen tasks for this change means steps too small to test on their own.

Put the limits in the prompt that generates the list instead of fixing the list afterwards. The course caps every task list at five tasks, with tests inside each task, so the review fits the lab block.

---

## Kiro: tasks.md

After you approve the design, ask Kiro for the task list:

```text
Write tasks.md for the daily-transfer-limit spec: at most 5 tasks in dependency order, each one small
reviewable change that names its files, with its tests inside the task, and each citing the
requirements it implements. Make test sub-tasks required, not optional. No setup or polish tasks and
no new dependencies; property-style cases use pytest.mark.parametrize.
```

Kiro writes `.kiro/specs/<name>/tasks.md`: a checklist of numbered tasks, often with nested sub-task checkboxes (1.1, 1.2), each ending with a `_Requirements: x.y_` line that cites acceptance criteria in `requirements.md` by number. A generated file can also contain checkpoint tasks ("ensure all tests pass") and end with notes and a task dependency graph that groups the tasks into waves. When every task ends with its own test run, separate checkpoint tasks add nothing.

Task 4 from Activity 03's Kiro solution:

```text
- [x] 4. Add the daily-limit rule
  - Add the `within_daily_outbound_limit` rule (detail states what remains, with `format_minor`), its
    title in `REJECTION_TITLES`, and its place in `DEFAULT_RULES` after `amount_within_tier_maximum`
    and before `sufficient_funds`.
  - Files: `src/payments/services/payment_rules.py`, `tests/test_payment_rules.py`,
    `tests/test_daily_limit.py`
  - Tests: in `tests/test_payment_rules.py`, the rule's parametrized case, reaching the limit exactly,
    the limit reported before insufficient funds, and the new code in the titles check; in
    `tests/test_daily_limit.py`, through the API, reaching the limit, exceeding it with the remaining
    amount, rejected and incoming payments not counting, the reset at 00:00 UTC, a replay after the
    limit, each tier's limit, and the audit event.
  - _Requirements: 2.1, 2.2, 2.3, 3.1, 3.2, 4.1, 4.2, 4.3, 5.1, 6.1_
```

If a test sub-task still carries the `*` marker after you asked for required tests, edit `tasks.md`: remove the marker, or fold the test into its parent task.

---

## Copilot + Spec Kit: /speckit-tasks and /speckit-analyze

`/speckit-tasks` reads `spec.md`, `plan.md`, the other design artifacts, and the constitution, and writes `tasks.md` in the feature folder. It takes the text after the command as context, so the caps go there:

```text
/speckit-tasks This is a change to an existing service: no Setup or Polish phases. At most 5 tasks
in dependency order, each one small reviewable change that names its files, with its tests inside
the task, and each citing the FRs it implements. No new dependencies; property-style cases use
pytest.mark.parametrize.
```

Every task follows one line format, `- [ ] T003 [P] [US1] Description with the file path`:

- **`T001`, `T002`, …** are sequential IDs in execution order.
- **`[P]`** marks a task that can run in parallel with others (different files, no dependency on an unfinished task).
- **`[US1]`** ties the task to user story 1 in `spec.md`. Setup, foundational, and polish tasks carry no story label.
- **Phases** group the tasks: Setup, Foundational, one phase per user story in priority order, then Polish. Activity 03's Copilot solution keeps a Foundational phase and the user-story phases and drops the other two.

T004 from that solution, which cites functional requirements at the end of the line:

```text
- [X] T004 [US1] [US2] [US3] Add the `within_daily_outbound_limit` rule, its title, and its place after
  `amount_within_tier_maximum` and before `sufficient_funds` in src/payments/services/payment_rules.py;
  parametrized boundary and order cases in tests/test_payment_rules.py; API tests in
  tests/test_daily_limit.py for reaching and exceeding the limit, the remaining amount, the midnight
  reset, each tier, the audit event, rejected and incoming payments not counting, and a replay after
  the limit (FR-002 to FR-006)
```

### Checking consistency with /speckit-analyze

`/speckit-analyze` reads `spec.md`, `plan.md`, `tasks.md`, and the constitution, and reports where they disagree. It's read-only: it changes no file, and it suggests remediation edits only if you ask for them. The report is a table of findings in six categories (duplication, ambiguity, underspecification, constitution alignment, coverage gaps, and inconsistency), each graded CRITICAL, HIGH, MEDIUM, or LOW, plus a coverage table that maps each requirement to the tasks that implement it. A conflict with the constitution is always CRITICAL.

Judge each finding before you act on it, and record a verdict with its evidence: the line in the spec, plan, tasks, or code that shows the finding is real, or that answers it. A real gap, such as a requirement no task tests, is fixed in `tasks.md` before you approve the list; an ambiguity that the spec's recorded clarification already settles needs no change.

---

## Reviewing and Approving the Task List

Review the list against the design and against five checks:

| # | Check |
|---|---|
| 1 | At most five tasks, in dependency order |
| 2 | Each task is one reviewable change and names its files |
| 3 | Each task cites the requirements it implements, and together they cover all of them |
| 4 | Tests are inside the tasks that need them, not a separate phase at the end |
| 5 | No setup or polish tasks, and no new dependency |

Also check that nothing in the list goes beyond the design. A task that adds an endpoint, a table, or a migration the design ruled out is a design change, and it goes back to the design approver.

Check 3 is easy to skim past, so get the mapping from the tool: in Spec Kit, the coverage table from `/speckit-analyze` answers it, and in Kiro you ask for the same mapping in a new chat session:

```text
For each acceptance criterion in requirements.md, name the task in tasks.md whose _Requirements:
line cites it. List any criterion that no task cites, and any task that cites none. Don't edit
anything.
```

The citations show which task implements each criterion. To check the tests as well, find for each criterion the test named in the list that would fail if the code broke it. Where there's none, add the test to the task, or record why the criterion needs none.

When the list passes, record the approval the same way as the requirements and design. In a team, commit it on its own and push it, and the approver comments on the change-request issue, citing the commit:

```powershell
git add .kiro/specs/daily-transfer-limit
git commit -m "CR-2048: tasks"
git push
git log -1 --format=%h
# e4c1a09
```

The comment on the change request's issue then reads, for example, "Tasks approved at commit e4c1a09." In the labs, the approval is an **Approved** line in `notes/03-implementation-log.md`. If the list changes after approval, for example when you add a task during implementation or `/speckit-converge` appends some, the changed list gets the same review and a new approval.

---

## Summary

- A good task is one reviewable change with its tests inside it, placed in dependency order, citing the requirements it implements and naming the files it changes; it updates any existing test it breaks, so the suite passes after every task.
- On an existing repo, generated lists tend to add setup and polish phases, separate or optional test tasks, a property-testing library, and too many tasks; cap them in the prompt at five tasks with tests inside each.
- Kiro's `tasks.md` uses nested checkboxes and `_Requirements: x.y_` lines; make any `*` optional test task required.
- Spec Kit's `tasks.md` uses `T001` IDs, `[P]` and `[US1]` labels, and phases; `/speckit-analyze` reports gaps and conflicts across the spec, plan, tasks, and constitution without editing anything.
- Approve the list like the earlier artifacts: check it, then, in a team, commit it alone, push, and comment on the issue with the commit SHA, or in the labs, add an **Approved** line to your log.
