# Activity 01: Orient the Assistant (Kiro)

## Instructions

Do this work in this activity's `kiro\end` folder, open in Kiro. It holds the Payments service with no
steering files yet. `kiro/solution/` shows one good answer: the same folder at the end of this
activity. Kiro's output varies, so compare what it covers, not how it's written.

**Time:** about 32 minutes.

### Task 1: Open the service and check what you're working with (5 min)

1. In Kiro, choose **File > Open Folder** and open
   `$HOME\aidlc-class\activities\01-orient-the-assistant\kiro\end`. Open only an `end` folder, never
   a folder above it: Kiro reads everything in the open folder, including the solutions. Trust the
   folder when Kiro asks, then set up the folder's Python environment and run the tests in a
   terminal (**Ctrl+`**), one command at a time:

   ```powershell
   py -m venv .venv
   ```

   ```powershell
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

2. Confirm the sign-in Kiro is using is your organization's identity provider, such as IAM Identity
   Center ([IAM](#glossary): Identity and Access Management) or your company sign-in: the account
   shown in Kiro's account menu, or the start uniform resource locator ([URL](#glossary)) Kiro shows
   when it asks you to reconnect. A personal Builder ID ([ID](#glossary): identifier), GitHub, or
   Google login isn't covered by your
   organization's settings and data terms.
3. Open Kiro's settings, find **Telemetry and Content**, and note whether **Content Collection for
   Service Improvement** is checked (organization accounts are opted out). Then open the **Memories**
   view and check that Memory is at **Don't use** (the default; **Off** in older builds), so a new
   session starts without memories from earlier ones.
4. Open the chat (**Ctrl+L**). Set the mode to **Supervised** (where the chat shows an Autopilot
   switch instead: off). Note which model the model picker shows.
5. Create `notes/01-orientation.md` with this heading, filled in:

   ```markdown
   # Activity 01: Orientation notes

   **Tool:** Kiro <version> · **Model:** <model or Auto> · **Mode:** Supervised · **Date:** <today>
   ```

**Expected:**
- `42 passed`.
- Your account, model, and mode are in your notes.

<details>
<summary>Hints</summary>

- With **Auto** in the model picker, Kiro chooses the model per request. Where your organization has
  an approved-model list, the picker offers only the models on it, and Auto only if it's on the list;
  ask your instructor what your organization's list is.

</details>

### Task 2: Ask how the service works, and verify every answer (11 min)

1. Start a new chat session (not a spec). Write a prompt that asks the three questions in
   [README.md](README.md#the-questions) and two of your own, and asks Kiro to cite the files and line
   numbers it used for each answer.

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

2. For each answer, open the cited code and the tests that cover it (not the docs), and decide:
   correct, partly correct, or wrong. In a table in your notes, record the question, a short answer,
   the evidence you opened, and your verdict.

**Expected:**
- Five rows, each with a verdict that rests on code or a test you opened yourself, not a document.

<details>
<summary>Hints</summary>

- Test names state behavior: start with `tests/test_payments_api.py` and
  `tests/test_payment_service.py`.

</details>

### Task 3: Generate the steering files, correct them, and ask again (13 min)

1. In the Kiro panel, under **Agent Steering & Skills** (**Steering** in older builds), choose
   **Generate Steering Docs** (where the section shows no such button: **+**, then the item for project
   or foundation steering files). Kiro reads the repository and writes `.kiro/steering/product.md`,
   `tech.md`, and `structure.md`.
2. Read each file against the code. Check at least:
   - the commands in `tech.md`, against `README.md` and `.github/workflows/ci.yml`;
   - the layers and where business rules live, against `src/payments/`;
   - every behavior `product.md` states, against the code, the tests, and your Task 2 table, not the
     docs.
3. Fix what's wrong or missing, in the editor or with a prompt that names the file, the statement, what
   the code says, and that nothing else changes. Record each correction in a table in your notes (file,
   what Kiro wrote, what the code says, change). Where a wrong statement here or in Task 2 came from a
   document, fix the document too and note the fix.

   <details>
   <summary>Possible prompt</summary>

   ```text
   In .kiro/steering/tech.md, the commands are wrong: every tool runs with the Python in the folder's .venv, as README.md shows (for example .venv\Scripts\python -m pytest). Replace the commands with the ones README.md shows, and change nothing else.
   ```

   </details>

4. Read `tests/test_conventions.py` and `scripts/check_dependencies.py`, and decide which architecture
   decision record ([ADR](#glossary)) rules a check enforces and which rest on the steering file alone. Record that split in your notes, below
   the corrections table. Then ask Kiro for a fourth file, `.kiro/steering/standards.md`
   (`inclusion: always`): for each ADR, one or two bullets stating the rule a change must follow,
   with an `#[[file:<path>]]` include; the synthetic-data and stay-inside-the-spec rules; a rule that
   files change only through the file-editing tools, never shell commands; no copied ADR text.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Create .kiro/steering/standards.md with front matter "inclusion: always". For each architecture decision in docs/adr/, write one or two bullets stating the rule a change must follow, and include the ADR with #[[file:<path>]]. Add that test data is synthetic, that changes stay inside the approved spec, and that files are changed only with the file-editing tools, never with shell commands. Don't copy the ADR text.
   ```

   </details>

5. Pick one rule the code follows that no ADR states and a newcomer would get wrong. Make sure a
   steering file states it, and record it in your notes with the file and line that show it.
6. In a new session, ask again a question whose answer was wrong in Task 2 (if none was, the one you
   trust least). Note why you chose it, and compare the two answers and what each one read.

**Expected:**
- Four files in `.kiro/steering/`, each one you've read line by line and accepted.
- At least one correction, the split between checked and unchecked ADR rules, and your rule, with its
  file and line, in your notes.
- The two answers compared.

### Task 4: Record governance (3 min)

1. Finish your notes with a **Governance check** section: your sign-in, the content-use and Memory
   settings, the model and whether it's on your organization's approved list, what went into prompts,
   what Kiro could do without asking, and the credits used (Kiro's usage panel).

**Expected:**
- `notes/01-orientation.md` covers every item in the [requirements](README.md#requirements).

When you're done, email your instructor.

## Reference

- Shared overview and the questions: [README.md](README.md)
- One good answer: [kiro/solution/](kiro/solution/)
- Concepts: [Orienting an Assistant in an Existing Codebase](../../docs/module-01-from-sdlc-to-aidlc/05-orienting-an-assistant-in-an-existing-codebase.md),
  [Failure Modes](../../docs/module-01-from-sdlc-to-aidlc/03-failure-modes.md)
- Worked example: [Demo 01](../../demos/01-orient-the-assistant/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **IAM** (Identity and Access Management): Amazon Web Services' identity service. IAM Identity Center is its sign-in service for organizations, one of the ways a company signs its users in to Kiro.
- **ID** (identifier): a name or code that picks out one thing. A Builder ID is a personal Amazon sign-in that Kiro accepts.
- **URL** (uniform resource locator): a web address. A start URL is the address of an organization's sign-in portal, which Kiro asks for when you sign in through your organization.
