# Activity 02: Requirements and Design (Kiro)

## Instructions

Do this work in this activity's `kiro\end` folder, open in Kiro. It starts where Activity 01's solution
ends: steering files in place and the architecture doc corrected. `kiro/solution/` shows one good
answer: the same folder at the end of this activity. Kiro's output varies, so compare what it covers,
not how it's written.

**Time:** about 35 minutes.

### Task 1: Draft, review, and approve the requirements (17 min)

1. In Kiro, choose **File > Open Folder**, open
   `$HOME\aidlc-class\activities\02-requirements-and-design\kiro\end`, and trust it. Set up the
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

2. Start a new chat session and choose **Spec** in the chat pane. Write a prompt with these parts,
   paste [the change request](README.md#the-change-request) below it, and send it; where Kiro asks for
   the kind of spec and the workflow, choose **Feature** (**Build a Feature** in some builds) and
   **Requirements-First** (**Requirements** in some builds):
   - the spec name `daily-transfer-limit` and change request ([CR](#glossary)) CR-2048
   - sources: only the change request and this repository
   - at most 6 requirements, with user stories and Easy Approach to Requirements Syntax ([EARS](#glossary)) criteria
   - nothing from **Out of scope**
   - the open question listed for the product owner, not answered
   - stop after `requirements.md`

   <details>
   <summary>Possible prompt</summary>

   ```text
   Create a feature spec named daily-transfer-limit for CR-2048 from the change request below. Use only the change request and this repository as sources. At most 6 requirements, each with a user story and EARS acceptance criteria, including the boundary cases the rules name. Leave out everything under "Out of scope". Don't answer the open question: list it at the end for the product owner. Stop after requirements.md so I can review it.
   ```

   </details>

3. Before you open `requirements.md`, list in `notes/02-spec-review.md` the boundary cases CR-2048's
   rules imply, each with the result a test would assert.
4. Open `.kiro/specs/daily-transfer-limit/requirements.md`, find the criterion that decides each case
   (a case with none fails check 3), then work through the six
   [requirements checks](README.md#the-review-checklists).
5. Fix problems in the editor, with a **Review** comment on the passage, or in the chat: name the
   criterion, the check it fails, and the change, and tell Kiro to change nothing else.
6. Give Kiro [the product owner's answer](README.md#the-product-owners-answer) to the day question,
   and say where it goes: the glossary, marked as the product owner's, and every criterion that uses
   it.

   <details>
   <summary>Possible prompt</summary>

   ```text
   The product owner answered: a day is the UTC calendar day, 00:00:00 to 23:59:59 UTC. Add it to the glossary as the product owner's answer, and use it in every acceptance criterion that depends on it.
   ```

   </details>

7. When all six checks pass, record the approval in your notes
   ([format](README.md#recording-an-approval)).

**Expected:**
- `42 passed`.
- The spec folder is `.kiro/specs/daily-transfer-limit/`, or the name Kiro chose; use that folder for
  the rest of the activity.
- If Kiro writes `design.md` before `requirements.md`, your settings default to Design-First: delete
  the spec folder in the editor and start the spec again, choosing Requirements-First.
- Each case on your boundary list names the criterion that decides it.
- At most six requirements; the glossary gives the day as the product owner's answer.
- `requirements.md` is the only spec file so far. Kiro sometimes writes the design without stopping;
  delete that `design.md` (Task 2 writes it).

<details>
<summary>Hints</summary>

- For the boundary list, find each rule's edge and the input just past it.

</details>

### Task 2: Draft, review, and approve the design (13 min)

1. Approve the requirements and ask for the design with a prompt that has these parts:
   - the requirements are approved
   - `design.md`, one page at most
   - existing patterns in `src/payments/` and the standards in steering
   - requirement numbers for each changed component
   - no new endpoint, table, or dependency unless a requirement needs one
   - where the day's outbound total comes from (a query over stored payments, the ledger, or a stored
     running total), and why the design rejects the others
   - test files and cases, `pytest.mark.parametrize`, no property-testing library

   <details>
   <summary>Possible prompt</summary>

   ```text
   The requirements are approved. Write design.md, at most one page. Follow the existing patterns in src/payments/ and the standards in steering. Name each component you change and the requirement numbers it serves. No new endpoint, table, or dependency unless a requirement needs one. Say where the day's outbound total comes from (a query over stored payments, the ledger, or a stored running total) and why you rejected the others. For testing, name the test files and cases and use pytest.mark.parametrize; no property-testing library and no Correctness Properties section.
   ```

   </details>

2. While Kiro drafts, work out from CR-2048 rule 6, your approved requirement on rule order, and
   `DEFAULT_RULES` (`src/payments/services/payment_rules.py`) the rejection code for a payment over the
   daily limit and short of funds, and for one over the per-payment maximum and the daily limit. Note
   both and why.
3. Review `design.md` against the six design checks, noting for each the design line that meets it
   and the architecture decision record ([ADR](#glossary)) or code line that confirms it; a check with no line is a finding. Check the rule's
   position against your two codes, and the total's source under design check 4.
4. Steer Kiro where the design breaks a check, as in Task 1, naming the ADR or file it breaks.
5. When all six checks pass, record the design approval in your notes.

**Expected:**
- Your two codes in your notes; the design's rule position gives both.
- A one-page `design.md` that passes all six checks, with the evidence for each in your notes.

### Task 3: Record the review (5 min)

1. Complete `notes/02-spec-review.md`: both checklists with what you found and changed, the two
   **Approved** lines, and a **Governance check** (who approved what, how the artifacts trace to
   CR-2048, and what went into your prompts).

**Expected:**
- Your notes cover every item in the [requirements](README.md#requirements).

When you're done, email your instructor.

## Reference

- Shared overview, the change request, checklists, and the product owner's answer: [README.md](README.md)
- One good answer: [kiro/solution/](kiro/solution/)
- Concepts: [Specs in Kiro](../../docs/module-02-spec-driven-development/03-specs-in-kiro.md),
  [Reviewing Requirements and Design](../../docs/module-02-spec-driven-development/05-reviewing-requirements-and-design.md)
- Worked example: [Demo 02](../../demos/02-requirements-and-design/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **EARS** (Easy Approach to Requirements Syntax): a pattern for requirements that pairs a condition with the system's response, such as WHEN … THE SYSTEM SHALL …; Kiro writes acceptance criteria this way.
- **UTC** (Coordinated Universal Time): the world's reference time, with no time-zone offset and no daylight saving time.
