# Activity 03: Tasks and Implementation (Kiro)

## Instructions

Do this work in this activity's `kiro\end` folder, open in Kiro. It starts where Activity 02's solution
ends: change request ([CR](#glossary)) CR-2048's requirements and design approved. `kiro/solution/` shows one good answer: the same
folder at the end of this activity. Kiro's output varies, so compare what it covers, not how it's
written.

**Time:** about 35 minutes.

### Task 1: Generate, review, and approve the tasks (10 min)

1. In Kiro, choose **File > Open Folder**, open
   `$HOME\aidlc-class\activities\03-tasks-and-implementation\kiro\end`, and trust it. Set up the
   folder's Python environment and run the tests in a terminal, one command at a time, and check the
   chat mode is **Supervised**:

   ```powershell
   py -m venv .venv
   ```

   ```powershell
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

2. Open `.kiro/specs/daily-transfer-limit/design.md` and ask Kiro for the task list. Tell it the design
   is approved, and give it the limits in the [task-list checklist](README.md#the-task-list-checklist),
   required test sub-tasks, and `pytest.mark.parametrize` for property-style cases.

   <details>
   <summary>Possible prompt</summary>

   ```text
   The design is approved. Write tasks.md for the daily-transfer-limit spec: at most 5 tasks in dependency order, each one small reviewable change that names its files, with its tests inside the task, and each citing the requirements it implements. Make test sub-tasks required, not optional. No setup or polish tasks and no new dependencies; property-style cases use pytest.mark.parametrize.
   ```

   </details>

3. For each task, find the tests or helpers in `tests/` that its change breaks, such as one that
   builds a class the task changes. Steer Kiro until each such task names and updates those files.
4. In a new chat session, ask, for each acceptance criterion in `requirements.md`, which test named in
   `tasks.md` would fail if the code broke that criterion, and which criteria no named test checks,
   without edits. Record each gap and your decision in a new `notes/03-implementation-log.md`: add
   the missing test to its task in `tasks.md`, or say why the criterion needs none.

   <details>
   <summary>Possible prompt</summary>

   ```text
   For each acceptance criterion in requirements.md, name the test listed in tasks.md that would fail if the code broke that criterion. List the criteria that no listed test checks. Don't edit anything.
   ```

   </details>

5. Steer Kiro until `tasks.md` passes the five checks, then add the approval to your log:
   `**Approved:** tasks, as the tech lead, after all five task-list checks passed.`

**Expected:**
- `42 passed`.
- At most five tasks; every acceptance criterion in `requirements.md` is in some task's
  `_Requirements:` line.
- A task that breaks an existing test names that test's file.
- Each criterion has a test in `tasks.md` that would fail if the code broke it, or a line in your log
  saying why it needs none.
- Where Kiro offers to keep optional tasks, make every task required.

### Task 2: Implement one task at a time (16 min)

1. In `tasks.md`, choose **Start task** on task 1 only. In the chat where the task runs, check the mode
   is **Supervised** before you accept anything. Don't use **Run All Tasks**: it runs the tasks in
   parallel waves without a review between them.
2. Follow [the loop](README.md#the-loop-for-every-task): read each proposed file and hunk against the
   [diff checklist](README.md#the-diff-checklist), and accept or reject it. To steer, name what's
   wrong, the rule that decides it, what to keep, and where to stop.

   <details>
   <summary>Possible prompt</summary>

   ```text
   The change to src/payments/api/payments.py isn't part of task 2, which names only clock.py and repositories/payments.py. Undo that change and keep the rest. Finish task 2 only; don't start task 3.
   ```

   </details>

3. When the task is done and its tests pass, add its row to your log.
4. Start each remaining task the same way, one at a time.

**Expected:**
- Each task reviewed and logged before the next started, with the tests passing after each (53 at the
  end in `kiro/solution/`; your count depends on the tests Kiro wrote).
- No accepted change to `pyproject.toml` or `requirements.txt`. Kiro often proposes `hypothesis`;
  reject the change and ask for `pytest.mark.parametrize` cases instead.
- Every task is checked off in `tasks.md`.
- No file written by a shell command. Kiro's task runner can propose one (such as `Set-Content`),
  which skips your review of each change: **Deny** it. Once the task stops, reply (a reply sent while
  edits wait for review discards them):

  ```text
  Write the changes with your file-editing tools, one file at a time, not a shell command, so I can review each change.
  ```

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

1. Finish `notes/03-implementation-log.md` with a **Governance check**: what you rejected or steered,
   that each change was small and reviewed separately, how you checked for new dependencies, the test
   data used, and any public-code match Kiro reported.

**Expected:**
- Your log covers every item in the [requirements](README.md#requirements).

When you're done, email your instructor.

## Reference

- Shared overview, the checklists, and the loop: [README.md](README.md)
- One good answer: [kiro/solution/](kiro/solution/)
- Concepts: [Implementing One Task at a Time](../../docs/module-03-implementation-and-testing/02-implementing-one-task-at-a-time.md),
  [Generating and Judging Tests](../../docs/module-03-implementation-and-testing/03-generating-and-judging-tests.md)
- Worked example: [Demo 03](../../demos/03-tasks-and-implementation/)

## Glossary

- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **UTC** (Coordinated Universal Time): the world's reference time, with no time-zone offset and no daylight saving time.
