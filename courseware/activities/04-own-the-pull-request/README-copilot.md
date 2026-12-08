# Activity 04: Own the Pull Request (GitHub Copilot + Spec Kit)

## Instructions

Do this work in this activity's `copilot\end` folder, open in Visual Studio Code ([VS Code](#glossary)) with GitHub Copilot. It starts
where Activity 03's solution ends: change request ([CR](#glossary)) CR-2048 implemented and tested, plus a teammate's pull request in
`review/`. `copilot/solution/` shows one good answer: the same folder at the end of this activity.
Copilot's output varies, so compare what it covers, not how it's written.

**Time:** about 32 minutes.

### Task 1: Review the change yourself first (9 min)

1. In VS Code, choose **File > Open Folder**, open
   `$HOME\aidlc-class\activities\04-own-the-pull-request\copilot\end`, and trust it. Set up the
   folder's Python environment and run the tests in a terminal, one command at a time:

   ```powershell
   py -m venv .venv
   ```

   ```powershell
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

2. Read each file in [the change](README.md#the-change). Work through the six checks in
   [README.md](README.md#the-self-review-checklist) and record each result with its evidence in
   `notes/04-self-review.md`.
3. Trace each functional requirement ([FR](#glossary)) in `specs/001-daily-transfer-limit/spec.md` to the code that implements it and the
   test that checks it, in a table in your notes. Code that no FR names is a finding.
4. Add an explain-back table: one row per changed file in `src/` and `tests/`, in your own words: what
   changed and the FR it serves. Look up any line you can't explain before you go on.

**Expected:**
- `53 passed`.
- Every FR has code and a test, and every changed source and test file has a row you wrote yourself.

### Task 2: Write the pull request description (5 min)

1. Write `notes/04-pr-description.md` yourself from `.github/pull_request_template.md`:
   `CR-2048: Daily outbound transfer limit` under **Change request**; links to `spec.md`, `plan.md`,
   `data-model.md`, and `tasks.md`; what changed and why, checkable against the code, with the known
   limitation (concurrent submissions, follow-up CR-2061); under **AI assistance** ([AI](#glossary): artificial intelligence), GitHub Copilot
   with Spec Kit and Manual permissions, the model (or Auto), and what Copilot generated and you
   edited, from `notes/03-implementation-log.md`. Tick only the boxes Task 1 confirmed.
2. Start a new chat and select **Ask**. With **Add Context**, attach your description, `spec.md`,
   `plan.md`, `tasks.md`, and the changed files. Write a prompt: list each sentence or ticked box the
   attached files don't support, with the file and line. Decide each objection against the code;
   correct the description where one holds.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Check the attached notes/04-pr-description.md against the attached spec, plan, and tasks and the attached files the change touched. List each sentence or ticked box in the description that these files don't support, with the file and line that contradicts it, or say that no file supports it.
   ```

   </details>

**Expected:**
- A description you can defend line by line, with only the boxes you confirmed ticked.

### Task 3: Review a teammate's pull request (13 min)

1. Read [the teammate's pull request](README.md#the-teammates-pull-request) description in
   `review/PR-description.md`. Before you read the diff, write in `notes/04-pr-review.md` the three
   things in the approved spec you'd check first in any implementation of CR-2048.
2. Start a new chat and select **Ask**. With **Add Context**, attach both `review/` files, `spec.md`,
   `plan.md`, and `.specify/memory/constitution.md`. Write a review prompt from these parts: the diff
   applies to the service before CR-2048, so judge it against the attached files, `docs/adr/`, and
   `dependency-policy.toml`, not against the code in the workspace; each finding with its file and
   line in the diff, the FR, principle, or architecture decision record ([ADR](#glossary)), the diff lines that show it, and its severity; check
   every claim and ticked box in the description; say which findings it read in the diff and which it
   inferred.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Review a teammate's pull request for CR-2048: the attached review/PR-description.md and review/cr-2048.diff. The diff applies to the service as it was before CR-2048, so judge it against the attached spec, plan, and constitution, the decisions in docs/adr/, and dependency-policy.toml, not against the code in this workspace. For each finding give the file and the line in the diff, the FR, principle, or ADR it concerns, the diff lines that show the problem, and how serious it is. Check every claim and ticked box in the description against the diff. Say which findings you read in the diff and which you're inferring.
   ```

   </details>

3. Compare the files Copilot discussed with the `diff --git` lines in `review/cr-2048.diff`, and ask it
   about any it skipped.
4. Triage every finding with the [table](README.md#triage-for-every-ai-finding): find the lines it
   cites in the diff, decide, and record the finding and your verdict. Then add the problems Copilot
   missed: check your three items from step 1, and run the
   [six self-review checks](README.md#the-self-review-checklist) on the diff.
5. Finish `notes/04-pr-review.md` with a review comment for each blocking problem (the file and line,
   the FR, principle, or ADR, and the change you ask for), your verdict (approve or request changes),
   and a **Governance check**: the untrusted files you gave Copilot, and what it changed.

**Expected:**
- Every AI finding has a verdict you checked in the diff.
- Each blocking comment cites a line in the diff and an FR, principle, or ADR.

### Task 4: Write your plan and finish (5 min)

1. Write `notes/04-personal-plan.md` from the
   [plan template](../../docs/module-04-owning-the-pull-request/04-making-the-method-routine.md#a-personal-four-week-plan):
   at least three real work items for the next four weeks, and its **Governance check**.
2. Finish `notes/04-self-review.md` with a **Governance check**: accountability, the human review your
   pull request still needs, and the agentic risks you checked (permission level, commands approved,
   any instruction aimed at an assistant in your changed files or in the teammate's pull request).

**Expected:**
- Your notes cover every item in the [requirements](README.md#requirements).

When you're done, email your instructor.

## Reference

- Shared overview and checklists: [README.md](README.md)
- One good answer: [copilot/solution/](copilot/solution/)
- Concepts: [Accountability and Self-Review](../../docs/module-04-owning-the-pull-request/01-accountability-and-self-review.md),
  [AI-Assisted Review and Its Limits](../../docs/module-04-owning-the-pull-request/02-ai-assisted-review-and-its-limits.md)
- Worked example: [Demo 04](../../demos/04-own-the-pull-request/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **AI** (artificial intelligence): software that does work that normally takes human judgment; here, the models behind Kiro and GitHub Copilot.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **FR** (functional requirement): a statement of what the system must do. Spec Kit numbers them FR-001, FR-002, and so on in `spec.md`.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course.
