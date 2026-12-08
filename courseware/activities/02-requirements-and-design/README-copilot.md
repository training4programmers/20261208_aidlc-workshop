# Activity 02: Requirements and Design (GitHub Copilot + Spec Kit)

## Instructions

Do this work in this activity's `copilot\end` folder, open in Visual Studio Code ([VS Code](#glossary)) with GitHub Copilot. It starts
where Activity 01's solution ends: instructions and constitution in place and the architecture doc
corrected. `copilot/solution/` shows one good answer: the same folder at the end of this activity.
Copilot's output varies, so compare what it covers, not how it's written.

**Time:** about 35 minutes.

### Task 1: Draft, review, and approve the spec (17 min)

1. In VS Code, choose **File > Open Folder**, open
   `$HOME\aidlc-class\activities\02-requirements-and-design\copilot\end`, and trust it. Set up the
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

2. In the Chat view, select **Agent** and check the permissions are **Manual permissions**. Write a
   prompt with these parts, paste [the change request](README.md#the-change-request) below it, then
   send:
   - `/speckit-specify SPECIFY_FEATURE_DIRECTORY=specs/001-daily-transfer-limit`, then change request ([CR](#glossary)) CR-2048
   - sources: only the change request and this repository
   - at most 6 functional requirements
   - nothing from **Out of scope**
   - "outbound", "completed", and "a day" each defined in one place and used with that meaning
     throughout (requirements check 6)
   - the open question marked NEEDS CLARIFICATION and left for `/speckit-clarify`, not asked now

   <details>
   <summary>Possible prompt</summary>

   ```text
   /speckit-specify SPECIFY_FEATURE_DIRECTORY=specs/001-daily-transfer-limit
   CR-2048: Daily outbound transfer limit. Write the specification for this existing service from the change request below. Use only the change request and this repository as sources. At most 6 functional requirements. Leave out everything under "Out of scope". Define "outbound", "completed", and "a day" in one place each, and use each with that meaning throughout. "A day" is the open question: mark it NEEDS CLARIFICATION and leave it for /speckit-clarify; don't ask me about it now.
   ```

   </details>

3. Approve its script commands. Before you open `spec.md`, list in
   `notes/02-spec-review.md` the boundary cases CR-2048's rules imply, each with the result a test
   would assert.
4. Run:

   ```text
   /speckit-clarify
   ```

   Answer the day question with the matching option's letter or the short reply in
   [the product owner's answer](README.md#the-product-owners-answer). Check that the spec records the
   answer as the product owner's; add the source where it doesn't.
5. Open `specs/001-daily-transfer-limit/spec.md`, find the functional requirement ([FR](#glossary)) or scenario that decides each case (a
   case with none fails check 3), then work through the six
   [requirements checks](README.md#the-review-checklists). Fix problems in `spec.md` or ask Agent:
   name the FR, the check it fails, and the change, and tell it to change nothing else.
6. When all six checks pass, record the approval in your notes
   ([format](README.md#recording-an-approval)).

**Expected:**
- `42 passed`.
- The spec is in `specs/001-daily-transfer-limit/`, and `.specify/feature.json` points at it
  (as in `copilot/solution/.specify/feature.json`).
- Each case on your boundary list names the FR or scenario that decides it.
- At most six FRs, the day recorded as the product owner's answer, and no NEEDS CLARIFICATION
  markers left. `/speckit-specify` sometimes asks the day question itself; answer it there the same
  way; `/speckit-clarify` then finds nothing to ask.
- `/speckit-clarify` can ask up to five questions. Answer the day question as in step 4, and any
  question CR-2048's text settles from that text; for any other, reply `done` and list it in
  your notes for the product owner.

<details>
<summary>Hints</summary>

- For the boundary list, find each rule's edge and the input just past it.

</details>

### Task 2: Draft, review, and approve the plan (13 min)

1. Ask for the design with a prompt that has these parts:
   - `/speckit-plan` and the stack: Python 3.11 or later, FastAPI, Pydantic v2, SQLAlchemy 2.1 on SQLite
   - existing patterns in `src/payments/`, the constitution, and the architecture decision records
     ([ADRs](#glossary))
   - `plan.md`, one page at most
   - no new endpoint, table, or dependency unless a requirement needs one
   - where the day's outbound total comes from (a query over stored payments, the ledger, or a stored
     running total), and why the plan rejects the others
   - tests with `pytest.mark.parametrize`, no property-testing library

   <details>
   <summary>Possible prompt</summary>

   ```text
   /speckit-plan Python 3.11 or later, FastAPI, Pydantic v2, SQLAlchemy 2.1 on SQLite. Follow the existing patterns in src/payments/, the constitution, and the ADRs in docs/adr/. Keep plan.md to one page. No new endpoint, table, or dependency unless a requirement needs one. Record where the day's outbound total comes from (a query over stored payments, the ledger, or a stored running total) and why you rejected the others. Tests with pytest and pytest.mark.parametrize; no property-testing library.
   ```

   </details>

2. While it runs, work out from CR-2048 rule 6, your approved requirement on rule order, and
   `DEFAULT_RULES` (`src/payments/services/payment_rules.py`) the rejection code for a payment over the
   daily limit and short of funds, and for one over the per-payment maximum and the daily limit. Note
   both and why.
3. Review the plan's files against the six design checks. For each check and each **Constitution
   Check** PASS, note the line that meets it and the ADR or code line that confirms it; one with no
   line is a finding. Check the rule's position against your two codes, and the total's source under
   design check 4.
4. Steer Agent where the plan breaks a check, as in Task 1, naming the ADR or file it breaks and the
   files to update.
5. When all six checks pass, record the design approval in your notes.

**Expected:**
- Your two codes in your notes; the plan's rule position gives both.
- A one-page `plan.md` that passes all six checks, with the evidence in your notes.
- Allow Spec Kit's script commands and folder creation. **Skip** a command that deletes or overwrites
  a file; Copilot then writes it with its edit tools.

### Task 3: Record the review (5 min)

1. Complete `notes/02-spec-review.md`: both checklists with what you found and changed, the two
   **Approved** lines, and a **Governance check** (who approved what, how the artifacts trace to
   CR-2048, and what went into your prompts).

**Expected:**
- Your notes cover every item in the [requirements](README.md#requirements).

When you're done, email your instructor.

## Reference

- Shared overview, the change request, checklists, and the product owner's answer: [README.md](README.md)
- One good answer: [copilot/solution/](copilot/solution/)
- Concepts: [Specs with Spec Kit](../../docs/module-02-spec-driven-development/04-specs-with-spec-kit.md),
  [Reviewing Requirements and Design](../../docs/module-02-spec-driven-development/05-reviewing-requirements-and-design.md)
- Worked example: [Demo 02](../../demos/02-requirements-and-design/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **FR** (functional requirement): a statement of what the system must do. Spec Kit numbers them FR-001, FR-002, and so on in `spec.md`.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course.
