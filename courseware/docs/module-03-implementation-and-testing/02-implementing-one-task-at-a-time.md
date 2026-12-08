# Implementing One Task at a Time

## Introduction

Implementation runs as a loop over the approved task list. You start one task, the assistant edits, you read the diff and accept, reject, or steer each change, you run the tests and lint yourself, and you commit with the task ID before starting the next task. Each pass ends with a commit you have read and can explain, and a row in your implementation log.

[Demo 03](../../demos/03-tasks-and-implementation/) runs this loop for CR-311 in Kiro and Copilot side by side. In [Activity 03](../../activities/03-tasks-and-implementation/) you run it for the CR-2048 tasks on the Payments service, without the commits: the lab folders are local, so each pass ends with your review, a passing test run, and a row in your log.

![A loop: start one task, the assistant edits, read the diff (accept, reject, or steer), run tests and lint, commit with the task ID, then the next task; when all tasks are done, the change goes to self-review](../../diagrams/png/03-one-task-at-a-time.png)

*Figure: The implementation loop. Each pass covers one task and ends in a commit; when every task is done, the change goes to self-review (Module 4).*

---

## The Loop

1. **Start one task.** Name the task, and only that task.
2. **The assistant edits.** Watch what it reads and proposes, at least for its first few steps; an early wrong assumption shapes everything after it.
3. **Read the diff.** Compare the changed files with the files the task names, and each hunk with the design and the ADRs. Accept, reject, or steer.
4. **Run the tests and lint yourself.**

   ```powershell
   git status --short                                 # new files show here, not in git diff
   git diff --stat
   .venv\Scripts\python -m pytest
   .venv\Scripts\python -m ruff check
   git diff --stat main -- pyproject.toml requirements.txt     # expect no output: no new dependency
   ```

5. **Commit with the task ID,** then add a row to `notes/03-implementation-log.md`: what the assistant changed, what you checked or changed, the test result, and the commit.

   ```powershell
   git add -A
   git commit -m "CR-2048 task 2: outbound total for a UTC day"
   ```

Run the tests yourself even when the assistant reports a green run. Its report can describe a subset of the suite, a run made before its last edit, or a summary of output you haven't seen. The commit per task gives each review a fixed boundary: if the next task goes wrong, `git restore .` returns the tracked files to this commit.

The lab folders have no Git history, so in the labs you read each change in the tool's diff view before you accept it, and when the assistant asks to run `.venv\Scripts\python -m pytest`, you approve it and read the output yourself.

---

## Kiro: Start Task in Supervised Mode

Set the chat mode to **Supervised** (where the chat shows an Autopilot switch instead, turn it off). In this mode Kiro proposes each change and waits for you to accept or reject it, per file or per hunk. Then open `tasks.md` and choose **Start task** on the next unchecked task only.

**Start task** runs the task in a new Execute Task session, through a sub-agent. Its edits come back either held for you to accept or reject per file, or already applied and listed as *n* files changed with **View changes** and **Revert changes**: read each one there, and revert what the task doesn't name. Settle pending edits before you send a steering prompt, because a prompt sent while edits wait for review discards them. The sub-agent can also propose a shell command that writes files (such as `Set-Content`). Deny it, since it skips your review and the checkpoints, and once the task stops, ask for the change through the file-editing tools. A steering rule that says to change files only with those tools keeps later tasks on them.

Don't use **Run All Tasks** for gated work. It runs the tasks in parallel waves, so several tasks' edits arrive together with no review or commit between them, and a failing test can't be traced to one task.

When Kiro finishes a task, it checks the task's box in `tasks.md`. Confirm the box against the diff and the test run before you move on.

Kiro also keeps checkpoints during a session, with Restore and Revert to roll back its file edits. They're useful for undoing an edit inside a task, but they don't track shell commands or MCP changes, and they aren't the history a reviewer sees. The commit per task is the durable record: it survives the session, appears in the pull request, and can be reverted on its own.

---

## Copilot: /speckit-implement Scoped to One Task

Use Agent with **Manual permissions** (the default). Copilot asks before it runs any terminal command your approval settings don't already allow (common read-only commands run without asking), and its file edits appear in the editor with **Keep** and **Undo** controls. **Restore Checkpoint** rolls the session's edits back to an earlier request, but it doesn't reverse terminal commands, and, like Kiro's checkpoints, it isn't the record a reviewer sees.

`/speckit-implement` is written to run the whole task list, phase by phase, running `[P]` tasks together and marking each finished task `[X]` in `tasks.md`. Scope it in the prompt:

```text
/speckit-implement Implement only T003, mark it [X] in tasks.md, and stop. Don't start T004.
```

Before it starts, the skill checks the checklists in the feature folder and asks before continuing if any item is unchecked. In a Git repository it also verifies `.gitignore` and may add patterns to it, so expect that file in an early diff and review it like any other edit.

While it works:

- **Read each terminal command before you approve it.** Expect Spec Kit's helper script (`.venv/Scripts/python.exe .specify/scripts/python/…`) at the start of each skill, plus `.venv\Scripts\python -m pytest` and `.venv\Scripts\python -m ruff check`; `pip install` or a command that deletes files is a reason to deny and ask why.
- **Keep or Undo each edit** after you've read it.
- **Check the `[X]`** against the diff. A task marked done whose tests aren't in the diff isn't done.
- **If it starts the next task anyway,** stop the request, Undo the extra edits, and repeat the prompt with the single task ID.

---

## Steering When the Assistant Drifts

Step in when the assistant edits a file the task doesn't name, reads the system time, adds a dependency, changes an existing test's assertions or helpers, or puts code where the design says it doesn't go. Reject or undo the change, then send a correction that names what's wrong, the rule that decides it, what to keep, and where to stop.

Two corrections in task 1 of CR-311, the Cards change in Demo 03, which adds the `card_must_not_be_frozen` decline rule:

**The rule at the end of the list.** The assistant appends `card_must_not_be_frozen` to the end of `DEFAULT_RULES`, after `merchant_category_allowed`. The requirements decline every authorization on a frozen card with `card_frozen`, and the design puts the rule directly after `card_must_be_open`:

```text
card_must_not_be_frozen is last in DEFAULT_RULES, so a frozen card over the cap declines with
over_authorization_cap. The requirements decline every authorization on a frozen card with
card_frozen: move the rule directly after card_must_be_open, keep the rest, and finish task 1 only.
```

With the rule last, the parametrized `card_frozen` case still passes, because it pairs the frozen card with an otherwise approvable purchase. A case that takes its expected result from the requirement, such as a frozen card over the cap, fails. Check placement and ordering against the spec while you read the diff, before a test generated in the same task can confirm the mistake.

**A test helper changed to pass.** The assistant's rule declines a card whose `frozen_reason` is set, so the parametrized `card_frozen` case, which builds a card with the `frozen` status and no reason, fails. The assistant then changes the `card()` helper in `tests/test_authorization_rules.py` to give every frozen card a reason, and the suite passes. The design makes `frozen` a card status, so the helper change hides a rule that reads the wrong field:

```text
Undo the change to the card() helper in tests/test_authorization_rules.py. The design makes frozen
a card status: make card_must_not_be_frozen check ctx.card.status, keep the test as it was, and
finish task 1 only.
```

A changed helper changes every test that uses it, so read a helper or fixture change as closely as a changed assertion.

If the same correction fails twice, undo the task's changes and start the task again in a new session, with the constraint in the first prompt.

---

## Optional: Checking the Result with /speckit-converge

After the last task, Spec Kit's `/speckit-converge` compares the code with the feature's spec, plan, and tasks. It treats those three artifacts as the only source of intent and the constitution as the constraints that govern it, and it assesses every task regardless of its checkbox. Each gap it finds is classed as missing, partial, contradicts (the code conflicts with the intent or a constitution principle), or unrequested (work nothing asked for).

For each gap it appends a task, with the next free ID, in a new `Phase N: Convergence` section at the end of `tasks.md`. It changes nothing else: no code, no spec, no plan, and no existing task. When nothing remains, it leaves `tasks.md` unchanged and reports that the feature has converged.

Appended tasks are new work: review them, approve the changed list, and implement them one at a time like the others. In both tracks, the finished change then goes to self-review (Module 4).

---

## Summary

- Implement one task per pass: start it, read the diff, run the tests and lint yourself, commit with the task ID (in a team; the lab folders have no commits), and record what you checked.
- In Kiro, use Supervised mode and **Start task** on one task; **Run All Tasks** runs parallel waves with no review between tasks. Checkpoints undo edits within a session, and commits are the record.
- In Copilot, use Agent with Manual permissions and scope `/speckit-implement` to one task ID; read each terminal command, Keep or Undo each edit, and check the `[X]` against the diff.
- Steer with a correction that names the problem, the rule that decides it, what to keep, and where to stop; check placement against the spec in the diff, since a test written from the code agrees with the code's mistakes, and read a changed test helper as closely as a changed assertion.
- `/speckit-converge` is an optional check after the last task: it appends a task for each gap and changes nothing else.
