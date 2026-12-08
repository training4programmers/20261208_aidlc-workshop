# Activity 01: Orient the Assistant (GitHub Copilot + Spec Kit)

## Instructions

Do this work in this activity's `copilot\end` folder, open in Visual Studio Code ([VS Code](#glossary)) with GitHub Copilot. It holds the
Payments service with Spec Kit's files (`.github/skills/` and `.specify/`) and no instructions or
constitution yet. `copilot/solution/` shows one good answer: the same folder at the end of this
activity. Copilot's output varies, so compare what it covers, not how it's written.

**Time:** about 32 minutes.

### Task 1: Open the service and check what you're working with (5 min)

1. In VS Code, choose **File > Open Folder** and open
   `$HOME\aidlc-class\activities\01-orient-the-assistant\copilot\end`. Open only an `end` folder,
   never a folder above it: Copilot reads everything in the open folder, including the solutions.
   Choose **Yes, I trust the authors**, then set up the folder's Python environment and run the
   tests in a terminal (**Ctrl+`**), one command at a time. The setup commands create the `.venv`
   folder whose Python the Spec Kit skills use.

   ```powershell
   py -m venv .venv
   ```

   ```powershell
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

2. Open the **Accounts** menu (bottom of the activity bar) and confirm Copilot is signed in with the
   GitHub account that holds your organization's Copilot seat, the only account your organization's
   policies cover.
3. In your Copilot settings on GitHub.com, under **Features**, set **Copilot Memory** to **Don't use
   memories**. Then search VS Code's settings (**Ctrl+,**) for `copilot memory` and turn off any memory
   setting it shows, so a new chat starts without facts Copilot stored about the repository earlier.
4. Open the Chat view (**Ctrl+Alt+I**) and check that the **Session Target** picker shows **Copilot**,
   not Local. Select the **Agent** agent, open the model picker, and note the model (for **Copilot
   Fusion**, its effort level too).
5. Check that the permissions picker shows **Manual permissions** (the default), and keep it there all
   day without switching to the **Autopilot** mode.
6. Create `notes/01-orientation.md` with this heading, filled in:

   ```markdown
   # Activity 01: Orientation notes

   **Tool:** GitHub Copilot in VS Code (Agent) · **Model:** <model, Auto, or Fusion and its effort level> · **Permissions:** Manual · **Date:** <today>
   ```

**Expected:**
- `42 passed`.
- If VS Code offers to use the new `.venv` environment for the workspace, accept.
- Your account, model, and permission level are in your notes.

### Task 2: Ask how the service works, and verify every answer (11 min)

1. Start a new chat (**+**) and select **Ask**. Write a prompt that asks the three questions in
   [README.md](README.md#the-questions) and two of your own, and asks Copilot to cite the files and
   line numbers it used for each answer.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Answer these questions about this repository. For each answer, cite the files and line numbers you used as evidence.
   1. What does a retry with the same Idempotency-Key and the same body return: status code, body, and headers?
   2. Can two different accounts use the same idempotency key?
   3. How are amounts represented, and where does the code get the current time?
   4. Which payments does the code treat as completed, and where is a payment's status set?
   5. Which payments does GET /accounts/{id}/payments list, and does a replayed request add a row?
   ```

   </details>

2. Expand the collapsed **Completed *n* steps** line at the top of the answer to see which files
   Copilot read. For each answer, open the cited code and the tests that cover it (not the docs), and
   decide: correct, partly correct, or wrong. In a table in your notes, record the question, a short
   answer, the evidence you opened, and your verdict.

**Expected:**
- Five rows, each with a verdict that rests on code or a test you opened yourself, not a document.

<details>
<summary>Hints</summary>

- Test names state behavior: start with `tests/test_payments_api.py` and
  `tests/test_payment_service.py`.

</details>

### Task 3: Generate the instructions and the constitution, correct them, and ask again (13 min)

1. In Agent, write a prompt that names the file (`.github/copilot-instructions.md`); says what it
   covers: commands, architecture, conventions, and architecture decision records ([ADRs](#glossary));
   points at the ADRs and docs instead of copying them; and caps its length.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Analyze this repository and write .github/copilot-instructions.md for AI coding agents: how to install, test, and lint it, the architecture and where business rules live, the conventions a change must follow, and the decisions in docs/adr/. Point at each ADR and at existing docs instead of copying them. Keep the file under 60 lines.
   ```

   </details>

2. Check it against the code, at least:
   - the commands, against `.github/workflows/ci.yml` and `pyproject.toml`;
   - the layers and where business rules live, against `src/payments/`;
   - every behavior it states, against the code, the tests, and your Task 2 table, not the docs.
3. Fix what's wrong or missing (**Keep** edits only after reading them), and record each correction in
   your notes (what Copilot wrote, what the code says, change). Where a wrong statement here or in
   Task 2 came from a document, fix the document too and note it.
4. Pick one rule the code follows that no ADR states and a newcomer would get wrong; note it with the
   file and line that show it. Then write a `/speckit-constitution` prompt, in Agent, from the ADRs and
   your instructions file: a principle per ADR, one for your rule, one for tests, the dependency
   approval rule, and a workflow with a recorded human approval between stages.

   <details>
   <summary>Possible prompt</summary>

   ```text
   /speckit-constitution Write the constitution for this existing service from the decisions in docs/adr/ and the conventions in .github/copilot-instructions.md: one principle per ADR, one for business rules as small ordered functions that never query the database, and one for tests with synthetic data. Add that no dependency is added without an approval in dependency-policy.toml, and a workflow section requiring a human approval, recorded with what was checked, between requirements, design, tasks, and implementation.
   ```

   </details>

5. Check every principle in `.specify/memory/constitution.md` against an ADR or the code, and delete
   the Sync Impact Report comment at the top.
6. In a new **Ask** chat, ask again a question whose answer was wrong in Task 2 (if none was, the one
   you trust least). Note why you chose it, and compare the two answers and the files each one read.

**Expected:**
- An instructions file and a constitution you've read line by line. Copilot sometimes writes
  `AGENTS.md` instead of the file you named; keep its content in `.github/copilot-instructions.md`.
- At least one correction and your rule, with its file and line, in your notes.
- The two answers compared.

### Task 4: Record governance (3 min)

1. Finish your notes with a **Governance check** section: your account and seat, the memory settings,
   the model and whether your organization enables it, what went into prompts, what Copilot could do
   without asking, and the AI Credits ([AI](#glossary): artificial intelligence) used, from **Copilot settings > Usage** on
   GitHub.com.

**Expected:**
- `notes/01-orientation.md` covers every item in the [requirements](README.md#requirements).

When you're done, email your instructor.

## Reference

- Shared overview and the questions: [README.md](README.md)
- One good answer: [copilot/solution/](copilot/solution/)
- Concepts: [Orienting an Assistant in an Existing Codebase](../../docs/module-01-from-sdlc-to-aidlc/05-orienting-an-assistant-in-an-existing-codebase.md),
  [Failure Modes](../../docs/module-01-from-sdlc-to-aidlc/03-failure-modes.md)
- Worked example: [Demo 01](../../demos/01-orient-the-assistant/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **AI** (artificial intelligence): software that does work that normally takes human judgment; here, the models behind Kiro and GitHub Copilot.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course.
