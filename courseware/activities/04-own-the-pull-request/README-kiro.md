# Activity 04: Own the Pull Request (Kiro)

## Instructions

Do this work in this activity's `kiro\end` folder, open in Kiro. It starts where Activity 03's solution
ends: change request ([CR](#glossary)) CR-2048 implemented and tested, plus a teammate's pull request in `review/`. `kiro/solution/`
shows one good answer: the same folder at the end of this activity. Kiro's output varies, so compare
what it covers, not how it's written.

**Time:** about 32 minutes.

### Task 1: Review the change yourself first (9 min)

1. In Kiro, choose **File > Open Folder**, open
   `$HOME\aidlc-class\activities\04-own-the-pull-request\kiro\end`, and trust it. Set up the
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
3. Trace each requirement in `.kiro/specs/daily-transfer-limit/requirements.md` to the code that
   implements it and the test that checks it, in a table in your notes. Code that no requirement
   names is a finding.
4. Add an explain-back table: one row per changed file in `src/` and `tests/`, in your own words: what
   changed and the requirement it serves. Look up any line you can't explain before you go on.

**Expected:**
- `53 passed`.
- Every requirement has code and a test, and every changed source and test file has a row you wrote
  yourself.

### Task 2: Write the pull request description (5 min)

1. Write `notes/04-pr-description.md` yourself from `.github/pull_request_template.md`:
   `CR-2048: Daily outbound transfer limit` under **Change request**; links to the three spec files;
   what changed and why, checkable against the code, with the known limitation (concurrent
   submissions, follow-up CR-2061); under **AI assistance** ([AI](#glossary): artificial intelligence), Kiro and its mode (Supervised), the model
   (or Auto), and what Kiro generated and you edited, from `notes/03-implementation-log.md`. Tick only
   the boxes Task 1 confirmed.
2. Start a new Kiro chat, Supervised, and write a prompt from these parts: check the description
   against the three spec files and the changed files; list each sentence or ticked box they don't
   support, with the file and line; change no files. Decide each objection against the code; correct
   the description where one holds.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Check notes/04-pr-description.md against .kiro/specs/daily-transfer-limit/requirements.md, design.md, and tasks.md, and against the files the change touched: src/payments/config.py, src/payments/clock.py, src/payments/repositories/payments.py, src/payments/services/payment_rules.py, src/payments/services/payment_service.py, tests/test_payment_rules.py, tests/test_daily_limit.py, docs/ARCHITECTURE.md, README.md, and CHANGELOG.md. List each sentence or ticked box those files don't support, with the file and line that contradicts it, or say that no file supports it. Don't change any files.
   ```

   </details>

**Expected:**
- A description you can defend line by line, with only the boxes you confirmed ticked.

### Task 3: Review a teammate's pull request (13 min)

1. Read [the teammate's pull request](README.md#the-teammates-pull-request) description in
   `review/PR-description.md`. Before you read the diff, write in `notes/04-pr-review.md` the three
   things in the approved requirements you'd check first in any implementation of CR-2048.
2. Start a new Kiro chat (not a spec), Supervised, and write a review prompt from these parts: the two
   files in `review/`; the diff applies to the service before CR-2048, so judge it against
   `.kiro/specs/daily-transfer-limit/`, the steering, `docs/adr/`, and `dependency-policy.toml`, not
   against the code in the folder; each finding with its file and line in the diff, the requirement or
   architecture decision record ([ADR](#glossary)), the diff lines that show it, and its severity; check every claim and ticked box in the
   description; say which findings it read in the diff and which it inferred; change no files.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Review a teammate's pull request for CR-2048. The description is in review/PR-description.md and the diff in review/cr-2048.diff. The diff applies to the service as it was before CR-2048, so judge it against .kiro/specs/daily-transfer-limit/requirements.md and design.md, the steering files, docs/adr/, and dependency-policy.toml, not against the code in this folder. For each finding give the file and the line in the diff, the requirement or ADR it concerns, the diff lines that show the problem, and how serious it is. Check every claim and ticked box in the description against the diff. Say which findings you read in the diff and which you're inferring. Don't change any files.
   ```

   </details>

3. Compare the files Kiro discussed with the `diff --git` lines in `review/cr-2048.diff`, and ask it
   about any it skipped.
4. Triage every finding with the [table](README.md#triage-for-every-ai-finding): find the lines it
   cites in the diff, decide, and record the finding and your verdict. Then add the problems Kiro
   missed: check your three items from step 1, and run the
   [six self-review checks](README.md#the-self-review-checklist) on the diff.
5. Finish `notes/04-pr-review.md` with a review comment for each blocking problem (the file and line,
   the requirement or ADR, and the change you ask for), your verdict (approve or request changes), and
   a **Governance check**: the untrusted files you gave Kiro, and what it changed.

**Expected:**
- Every AI finding has a verdict you checked in the diff.
- Each blocking comment cites a line in the diff and a requirement or ADR.

### Task 4: Write your plan and finish (5 min)

1. Write `notes/04-personal-plan.md` from the
   [plan template](../../docs/module-04-owning-the-pull-request/04-making-the-method-routine.md#a-personal-four-week-plan):
   at least three real work items for the next four weeks, and its **Governance check**.
2. Finish `notes/04-self-review.md` with a **Governance check**: accountability, the human review your
   pull request still needs, and the agentic risks you checked (mode, commands approved, any
   instruction aimed at an assistant in your changed files or in the teammate's pull request).

**Expected:**
- Your notes cover every item in the [requirements](README.md#requirements).

When you're done, email your instructor.

## Reference

- Shared overview and checklists: [README.md](README.md)
- One good answer: [kiro/solution/](kiro/solution/)
- Concepts: [Accountability and Self-Review](../../docs/module-04-owning-the-pull-request/01-accountability-and-self-review.md),
  [AI-Assisted Review and Its Limits](../../docs/module-04-owning-the-pull-request/02-ai-assisted-review-and-its-limits.md)
- Worked example: [Demo 04](../../demos/04-own-the-pull-request/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **AI** (artificial intelligence): software that does work that normally takes human judgment; here, the models behind Kiro and GitHub Copilot.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
