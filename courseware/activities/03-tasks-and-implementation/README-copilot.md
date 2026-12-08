# Activity 03: Tasks and Implementation (GitHub Copilot + Spec Kit)

## Instructions

Do this work in this activity's `copilot\end` folder, open in Visual Studio Code ([VS Code](#glossary)) with GitHub Copilot. It starts
where Activity 02's solution ends: change request ([CR](#glossary)) CR-2048's spec and plan approved, and `.specify/feature.json`
pointing at them. `copilot/solution/` shows one good answer: the same folder at the end of this
activity. Copilot's output varies, so compare what it covers, not how it's written.

**Time:** about 35 minutes.

### Task 1: Generate, analyze, and approve the tasks (10 min)

1. In VS Code, choose **File > Open Folder**, open
   `$HOME\aidlc-class\activities\03-tasks-and-implementation\copilot\end`, and trust it. Set up the
   folder's Python environment and run the tests in a terminal, one command at a time (the setup
   commands create the `.venv` the skills use):

   ```powershell
   py -m venv .venv
   ```

   ```powershell
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

2. In Agent (**Manual permissions**), write a `/speckit-tasks` prompt with the limits in the
   [task-list checklist](README.md#the-task-list-checklist) after the command, and
   `pytest.mark.parametrize` for property-style cases.

   <details>
   <summary>Possible prompt</summary>

   ```text
   /speckit-tasks This is a change to an existing service: no Setup or Polish phases. At most 5 tasks in dependency order, each one small reviewable change that names its files, with its tests inside the task, and each citing the FRs it implements. No new dependencies; property-style cases use pytest.mark.parametrize.
   ```

   </details>

3. For each task, find the tests or helpers in `tests/` that its change breaks, such as one that
   builds a class the task changes. Edit `tasks.md` until each such task names and updates those files.
4. Check that the artifacts agree:

   ```text
   /speckit-analyze
   ```

   Record a verdict (real or not) for every finding in a new `notes/03-implementation-log.md`, with
   the line in the spec, plan, tasks, or code that decides it. Fix each real finding in `tasks.md`.
5. Check `tasks.md` against the five checks, then add the approval to your log:
   `**Approved:** tasks, as the tech lead, after all five task-list checks passed.`

**Expected:**
- `42 passed`.
- At most five tasks; every functional requirement ([FR](#glossary)) in `spec.md` appears in some task.
- A task that breaks an existing test names that test's file.
- Each analysis finding has a verdict and evidence in your log. Where `/speckit-analyze` first asks
  whether to suggest remediations, answer No: you judge each finding yourself, and the report follows.

### Task 2: Implement one task at a time (16 min)

1. Write a `/speckit-implement` prompt that names one task identifier ([ID](#glossary)), limits the change to the files that
   task names, asks for the task to be marked `[X]` in `tasks.md`, and says to stop before the next
   task.

   <details>
   <summary>Possible prompt</summary>

   ```text
   /speckit-implement Implement only T001, changing only the files T001 names. Mark it [X] in tasks.md and stop; don't start T002.
   ```

   </details>

2. Follow [the loop](README.md#the-loop-for-every-task): read each terminal command before approving
   it, then read every changed file against the [diff checklist](README.md#the-diff-checklist), and
   **Keep** or **Undo** each edit. To steer, name what's wrong, the rule that decides it, what to keep,
   and where to stop.

   <details>
   <summary>Possible prompt</summary>

   ```text
   The change to src/payments/api/payments.py isn't part of T002, which names only clock.py and repositories/payments.py. Undo that change and keep the rest. Finish T002 only; don't start T003.
   ```

   </details>

3. Check that the `[X]` matches what changed and that the tests passed, then add the task's row to
   your log.
4. Implement each remaining task the same way, changing the task ID in the prompt.

**Expected:**
- Each task reviewed and logged before the next started, with the tests passing after each (53 at the
  end in `copilot/solution/`; your count depends on the tests Copilot wrote).
- No kept change to `pyproject.toml` or `requirements.txt`. Copilot often proposes `hypothesis`;
  **Undo** the change and ask for `pytest.mark.parametrize` cases instead.
- Only the files the task names changed. Agent sometimes starts the next task anyway; stop the
  request, **Undo** the extra edits, and send the prompt again with the single task ID.
- **Skip** a command that rewrites files (such as `.venv\Scripts\python -m ruff format`); Copilot
  then makes the change as an edit you can **Keep**.

### Task 3: Check that the tests mean something (6 min)

1. Pick one CR-2048 rule to break: where the Coordinated Universal Time ([UTC](#glossary)) day starts, the rule order (rule 6), or that
   received payments don't count (rule 3). In your log, write the change and the tests you expect to
   fail.
2. Make the change in the editor and run the tests:

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

3. Record which tests failed. Where none did, record the gap and the smallest test that would catch the
   change, with its expected value from the requirement.
4. Undo the change in the editor (**Ctrl+Z**, then save) and run the tests again:

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

**Expected:**
- Your log names the change, your prediction, and the tests that failed; after the undo, as many
  tests pass as before the change.

### Task 4: Record governance (3 min)

1. Finish `notes/03-implementation-log.md` with a **Governance check**: what you undid or steered, that
   each change was small and reviewed separately, how you checked for new dependencies, the test data
   used, and any public-code match Copilot reported.

**Expected:**
- Your log covers every item in the [requirements](README.md#requirements).

When you're done, email your instructor.

## Reference

- Shared overview, the checklists, and the loop: [README.md](README.md)
- One good answer: [copilot/solution/](copilot/solution/)
- Concepts: [Implementing One Task at a Time](../../docs/module-03-implementation-and-testing/02-implementing-one-task-at-a-time.md),
  [Generating and Judging Tests](../../docs/module-03-implementation-and-testing/03-generating-and-judging-tests.md)
- Worked example: [Demo 03](../../demos/03-tasks-and-implementation/)

## Glossary

- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **FR** (functional requirement): a statement of what the system must do. Spec Kit numbers them FR-001, FR-002, and so on in `spec.md`.
- **ID** (identifier): a name or code that picks out one thing. In `tasks.md`, each task has an ID such as `T001`.
- **UTC** (Coordinated Universal Time): the world's reference time, with no time-zone offset and no daylight saving time.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course.
