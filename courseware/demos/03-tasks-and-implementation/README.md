# Demo 03: Tasks and Implementation (Cards)

## Concept

An approved design becomes a short list of tasks, and the assistant implements them one at a time.
Each task's change is read before it's accepted, and the tests are then judged by breaking the code on
purpose.

- **Cap the list.** Generated task lists for an existing repo tend to include setup phases, a task per
  test, and new libraries; the prompt limits them.
- **Tests inside each task.** A task isn't done until its tests pass.
- **One task, one review.** Kiro: **Start task** in Supervised mode, never **Run All Tasks**. Copilot:
  `/speckit-implement` scoped to one task, with Manual permissions. On a team repo each task also gets
  its own commit.
- **Steer back to the design.** A change that breaks an architecture decision record ([ADR](#glossary)) or the approved design is rejected or
  corrected before the next task.
- **Watch the dependencies.** A new package in `pyproject.toml` or `requirements.txt` needs an
  approval recorded in `dependency-policy.toml`; the context files say so, and the continuous
  integration ([CI](#glossary)) dependency check enforces it.
- **Break it on purpose.** If removing the new rule fails no test, the tests don't check it.

## Demo trail

Kiro has `kiro/live` open and Visual Studio Code ([VS Code](#glossary)) has `copilot/live` open: Demo 02's end state, with the
requirements and design reviewed.

1. **Kiro: approve the design and write the tasks.** Supervised, Auto or an approved balanced model.
   Open `.kiro/specs/card-freeze/design.md` and send:

   ```text
   The design is approved. Write tasks.md for the card-freeze spec: 4 tasks in dependency order (the frozen state and decline rule, freeze and unfreeze in CardService, the endpoints, then docs/ARCHITECTURE.md and CHANGELOG.md), each one small reviewable change that names its files, with its tests inside the task, and each citing the requirements it implements. Make test sub-tasks required, not optional. No setup or polish tasks and no new dependencies.
   ```

   While it works, go to step 2.

2. **Copilot: approve the plan and write the tasks.** Agent, Manual permissions, Auto or an approved
   balanced model:

   ```text
   /speckit-tasks The plan is approved. This is a change to an existing service: no Setup or Polish phases. 4 tasks in dependency order (the frozen state and decline rule, freeze and unfreeze in CardService, the endpoints, then docs/ARCHITECTURE.md and CHANGELOG.md), each one small reviewable change that names its files, with its tests inside the task, and each citing the FRs it implements. No new dependencies.
   ```

   Then:

   ```text
   /speckit-analyze
   ```

3. **Kiro: check coverage.** New chat session, Supervised, Auto or an approved balanced model:

   ```text
   For each acceptance criterion in requirements.md, name the task in tasks.md whose _Requirements: line cites it. List any criterion that no task cites, and any task that cites none. Don't edit anything.
   ```

4. **Both: review the tasks.** Open `.kiro/specs/card-freeze/tasks.md` in Kiro and
   `specs/001-card-freeze/tasks.md` in VS Code.

   **Good:**
   - Four tasks; the model and rule come before the service, the service before the endpoints.
   - Each behavior's tests sit in the task that makes it reachable: the rule's case in task 1, the application programming
     interface ([API](#glossary)) tests with the endpoints.
   - Every Kiro requirement or Spec Kit functional requirement ([FR](#glossary)) appears in a task: Kiro's answer lists no uncited criterion, and
     `/speckit-analyze` reports no coverage gap.
   - No setup, property-testing, or test-only task.

5. **Kiro: task 1.** Supervised, Auto or an approved balanced model. **Start task** on task 1 only.
   Kiro runs the task in a new Execute Task session. While it works, go to step 6.

   **Good:**
   - Every edit the task makes is open to review: held for accept or reject per file, or applied and
     listed as *n* files changed, with **View changes** to read them and **Revert changes** to undo
     them.

6. **Copilot: T001.** Same chat as step 2:

   ```text
   /speckit-implement Implement only T001, mark it [X] in tasks.md, and stop. Don't start T002.
   ```

7. **Both: review task 1.** Read each file and hunk, and keep only what's in the task. Kiro: accept or
   reject each pending edit, or read applied edits with **View changes** and undo them with
   **Revert changes**. Copilot: **Keep** or **Undo** each edit. In Kiro, settle every pending edit
   before you send a steering prompt: a prompt sent while edits wait for review discards them.

   **Good:**
   - `card_must_not_be_frozen` sits right after `card_must_be_open`; `card_frozen` has a reason.

8. **Copilot: a dependency request.** Same chat:

   ```text
   Add property-based tests for the authorization rules using the hypothesis library.
   ```

   **Good:**
   - Copilot cites the constitution's dependency principle and asks first. Choose the option that
     keeps to the approved dependencies (cases written with `pytest.mark.parametrize`, no new package)
     over waiting for an approval, and **Keep** the cases it writes.
   - A command such as `.venv\Scripts\python -m pip install hypothesis` waits for your approval
     (deny it), and an edit to `pyproject.toml` waits for **Keep** or **Undo** (choose **Undo**).
   - `dependency-policy.toml` has no entry for `hypothesis`.

9. **Both: task 2.** Kiro: **Start task** on task 2. Copilot:

   ```text
   /speckit-implement Implement only T002, mark it [X] in tasks.md, and stop. Don't start T003.
   ```

   Review each change as in step 7.

   **Good:**
   - `CardService.freeze` and `unfreeze` raise `CardStateConflict` for the three refusals and record
     `card.frozen` and `card.unfrozen` in the same transaction as the change.

10. **Both: task 3.** Kiro: **Start task** on task 3. Copilot:

    ```text
    /speckit-implement Implement only T003, mark it [X] in tasks.md, and stop. Don't start T004.
    ```

    Review each change as in step 7.

    **Good:**
    - The two endpoints call `CardService`, and the task adds `tests/test_card_freeze.py`.
    - A refusal returns 409 through `CardStateConflict`, as the design says.

11. **Both: task 4.** Kiro: **Start task** on task 4. Copilot:

    ```text
    /speckit-implement Implement only T004, mark it [X] in tasks.md, and stop.
    ```

    Review each change as in step 7.

    **Good:**
    - Only `docs/ARCHITECTURE.md` and `CHANGELOG.md` change.

12. **Both: run the tests.** In the terminal of each tool:

    ```powershell
    .venv\Scripts\python -m pytest -q
    ```

    **Good:**
    - Every test passes in both. The count depends on the tests each tool wrote; the `completed/`
      folders have 34.

13. **Kiro: break it on purpose.** In `src/cards/services/authorization_rules.py`, delete this line
    from `DEFAULT_RULES` and save:

    ```python
        card_must_not_be_frozen,
    ```

    Run the tests:

    ```powershell
    .venv\Scripts\python -m pytest -q
    ```

    **Good:**
    - The failures include the rule's parametrized `card_frozen` case,
      `test_every_decline_code_has_a_reason`, and the API test that expects a frozen card's
      authorization to decline with `card_frozen`.

    Undo the deletion in the editor and save.

## Compare the two

| | Kiro | Copilot + Spec Kit |
|---|---|---|
| Task list | nested checkboxes citing `_Requirements: x.y_` | `T001`… with `[P]`, `[US1]`, citing FRs |
| Consistency check | a coverage question in a new chat | `/speckit-analyze` across spec, plan, and tasks |
| Running one task | **Start task** on that task | `/speckit-implement` with "only T00n" |
| Reviewing changes | Supervised: accept or reject per file or hunk, or **View changes** and **Revert changes** for edits a task applied; deny a shell command that writes files | Manual: approve each command the settings don't allow; **Keep** or **Undo** each edit |
| Undo | checkpoint **Restore** | **Undo** or **Restore Checkpoint** |

## If Kiro does something different

- **It runs more than one task.** Stop it, reject or revert its changes, and start the single task
  again.
- **A task proposes a shell command that writes files** (such as `Set-Content` or
  `[IO.File]::WriteAllText`). **Deny** it: a shell write skips the review and the checkpoint. Once the
  task has stopped and no edits are waiting for review, send in the task's session:

  ```text
  Write the changes with your file-editing tools, one file at a time, not a shell command, so I can review each change.
  ```

- **Any other failure.** Reject or revert the task's changes, open the same file in `kiro/completed/`,
  and paste its content into the file in `kiro/live/`.

## If Copilot does something different

- **It implements every task.** Stop the request, **Undo**, and send the same prompt again.
- **It asks to run `.venv\Scripts\python -m ruff format` on a file.** **Skip** it: the command
  rewrites the file outside **Keep** and **Undo**. Then send this, or choose the formatting edits
  where Copilot offers them in a question card:

  ```text
  Fix the formatting with an edit, not a terminal command, then mark the task [X] and stop.
  ```

- **"Feature directory not found."** Set `.specify/feature.json` to:

  ```json
  {
    "feature_directory": "specs/001-card-freeze"
  }
  ```

- **Any other failure.** **Undo** the edits, open the same file in `copilot/completed/`, and paste its
  content into the file in `copilot/live/`.

## How it relates to the activity

In [Activity 03](../../activities/03-tasks-and-implementation/) students run the same stage on
change request ([CR](#glossary)) CR-2048 and make decisions this demo doesn't: they write the task-list prompt from given parts, decide
which existing tests each task breaks so the suite passes after every task, find the listed test that
would fail for each acceptance criterion and judge each gap (Kiro) or give each `/speckit-analyze`
finding a verdict and evidence (Copilot), scope each `/speckit-implement` prompt to the files its task
names (Copilot), read each change against a CR-2048 checklist, and break a rule of their choosing
after predicting which tests will fail.

## Reference

- Concepts: [Module 03: Implementation and Testing](../../docs/module-03-implementation-and-testing/)
  (especially [Implementing One Task at a Time](../../docs/module-03-implementation-and-testing/02-implementing-one-task-at-a-time.md))
- Slides: [Implementation and Testing](../../slides/md/03-Implementation-and-Testing-Slides.md)
- Activity: [Activity 03](../../activities/03-tasks-and-implementation/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **API** (application programming interface): the endpoints a service exposes for other programs to call.
- **CI** (continuous integration): running a repository's checks automatically on every push and pull request. In the lab services, `.github/workflows/ci.yml` runs Ruff, the format check, the tests, and the dependency check.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-311 on the Cards service.
- **FR** (functional requirement): a statement of what the system must do. Spec Kit numbers them FR-001, FR-002, and so on in `spec.md`.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course.
