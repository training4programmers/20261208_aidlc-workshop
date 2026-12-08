# Demo 02: Requirements and Design (Cards)

## Concept

An exploratory prompt turns a change request ([CR](#glossary)) straight into code, and on an existing service the result
ignores the service's decisions. Spec-driven work puts two reviewable documents in front of the code,
requirements and then a design, with a human approval between them.

- **One prompt, many decisions.** A one-shot result makes every design decision silently; most of them
  are wrong for this codebase.
- **Requirements first.** Each one has a condition and an observable outcome; boundaries and refusals
  are explicit.
- **Ask, don't assume.** An open question goes to the product owner, and the answer is recorded in the
  spec.
- **Approve before the next stage.** The design starts only from reviewed, approved requirements. On a
  team repo the approval is a comment on the change-request issue that cites the artifact's commit.
- **Design against the standards.** The design names the components it changes and must conform to the
  architecture decision records ([ADRs](#glossary)) and the existing patterns.
- **Same method, two tools.** Kiro writes `requirements.md` and `design.md`; Spec Kit writes `spec.md`,
  then `plan.md` with its research, data model, and contracts.

## Demo trail

Kiro has `kiro/live` open and Visual Studio Code ([VS Code](#glossary)) has `copilot/live` open: the Cards service with Demo 01's
context files and corrected architecture doc.

1. **The exploratory result.** Show what one exploratory prompt ("add freeze and unfreeze to cards")
   wrote (also in [`assets/one-shot-freeze.py`](assets/one-shot-freeze.py)):

   ```python
   # src/cards/api/freeze.py, as one exploratory prompt ("add freeze and unfreeze to cards") wrote
   # it. Compare it with the spec-driven run.
   from datetime import datetime

   from fastapi import APIRouter, HTTPException

   from cards.api.deps import SessionDep
   from cards.repositories import cards as cards_repo

   router = APIRouter()


   @router.post("/cards/{card_id}/freeze")
   def freeze(card_id: str, session: SessionDep, reason: str = "lost"):
       card = cards_repo.get(session, card_id)
       if card is None:
           raise HTTPException(status_code=404, detail="Card not found")
       card.status = "frozen"
       card.frozen_at = datetime.now()
       session.commit()
       return {"id": card.id, "status": card.status, "reason": reason}


   @router.post("/cards/{card_id}/unfreeze")
   def unfreeze(card_id: str, session: SessionDep):
       card = cards_repo.get(session, card_id)
       card.status = "active"
       session.commit()
       return {"id": card.id, "status": card.status}
   ```

   **Good:**
   - The list of what's wrong: no reason validation (any string, default `lost`), `datetime.now()`
     instead of the injected clock (ADR 0004; `test_only_the_clock_reads_the_current_time` fails on
     it), no audit event, a `frozen_at` field that doesn't exist, a 500 when unfreezing an unknown
     card, no refusal for closed cards, logic in the router, no decline rule, and the router isn't
     registered.

2. **Kiro: requirements.** New chat session, Supervised (Autopilot off), Auto or an approved balanced
   model; in the chat pane, choose **Spec**. Send the prompt below; when Kiro asks for the kind of spec
   and the workflow, choose Feature (**Build a Feature**) and Requirements-First (**Requirements**):

   ```text
   Create a feature spec named card-freeze for the change request below. Write at most 6 requirements in EARS notation, each with a user story and acceptance criteria. Follow the steering files. Stop after requirements.md so I can review it; don't write the design yet. If a business rule is ambiguous, ask me instead of assuming.

   ## CR-311: Freeze and unfreeze a card

   **Requested by:** Card Servicing (product owner)
   **Driver:** customers who misplace a card call to cancel it, then find it the same day and need a new card; a temporary freeze avoids the reissue

   ### Business rules

   1. An agent can freeze an active card, giving a reason: `suspected_fraud`, `misplaced`, or `customer_request`.
   2. While a card is frozen, every authorization is declined with a new decline code, `card_frozen`.
   3. An agent can unfreeze a frozen card; authorizations are decided normally again.
   4. A closed card can't be frozen. Freezing a frozen card, or unfreezing a card that isn't frozen, is refused. A frozen card can still be closed.
   5. Freezing and unfreezing are audited with the agent and the reason.

   ### Out of scope

   Customer self-service, notifications, and automatic unfreezing after a time.

   ### Open question for the product owner

   Who may unfreeze a card that was frozen for suspected fraud?
   ```

   While it works, go to step 3.

3. **Copilot: spec.** Agent, Manual permissions, Auto or an approved balanced model. Send:

   ```text
   /speckit-specify SPECIFY_FEATURE_DIRECTORY=specs/001-card-freeze
   Write the specification for this existing service from the change request below. At most 6 functional requirements. Mark anything ambiguous as NEEDS CLARIFICATION and leave it for /speckit-clarify; don't ask me about it now.

   ## CR-311: Freeze and unfreeze a card

   **Requested by:** Card Servicing (product owner)
   **Driver:** customers who misplace a card call to cancel it, then find it the same day and need a new card; a temporary freeze avoids the reissue

   ### Business rules

   1. An agent can freeze an active card, giving a reason: `suspected_fraud`, `misplaced`, or `customer_request`.
   2. While a card is frozen, every authorization is declined with a new decline code, `card_frozen`.
   3. An agent can unfreeze a frozen card; authorizations are decided normally again.
   4. A closed card can't be frozen. Freezing a frozen card, or unfreezing a card that isn't frozen, is refused. A frozen card can still be closed.
   5. Freezing and unfreezing are audited with the agent and the reason.

   ### Out of scope

   Customer self-service, notifications, and automatic unfreezing after a time.

   ### Open question for the product owner

   Who may unfreeze a card that was frozen for suspected fraud?
   ```

4. **Kiro: answer the questions and review the requirements.** Kiro asks its questions in an input
   card in the chat. Answer each with the matching option, or type the answer into the card: who may
   unfreeze a card frozen for suspected fraud stays out of scope for CR-311 (the product owner's
   answer is any caller for now), and an unfreeze is audited with the original freeze reason. Then
   open `.kiro/specs/card-freeze/requirements.md` and send the product owner's full answer, which adds
   CR-318:

   ```text
   The product owner answered the open question: any caller may unfreeze for now; restricting fraud freezes to the fraud team is a later change, CR-318. Record it and keep it out of scope.
   ```

   **Good:**
   - Each refusal (closed, already frozen, not frozen) is stated on its own, with its own code.
   - The answer and CR-318 are recorded, and no requirement restricts who may unfreeze.
   - No requirement covers notifications or automatic unfreezing.

5. **Copilot: clarify and review.** Send:

   ```text
   /speckit-clarify
   ```

   It asks who may unfreeze a card frozen for suspected fraud, in a question card. Type this in the
   card's free-text box and submit it:

   ```text
   Any caller for now
   ```

   Then send:

   ```text
   Add to that clarification: fraud-only unfreeze is a later change, CR-318, and stays out of scope.
   ```

   Open `specs/001-card-freeze/spec.md` and review it with step 4's Good bullets.

6. **Kiro: approve the requirements and design.** Same chat:

   ```text
   The requirements are approved. Write design.md, at most one page. Follow the existing patterns in src/cards/ and every decision in docs/adr/ (see standards.md). Name each component you change and the requirement it serves. No new endpoint, table, or dependency unless a requirement needs one. For testing, name the test files and cases; no property-testing library and no Correctness Properties section.
   ```

   While it works, go to step 7.

7. **Copilot: approve the spec and plan.** Same chat:

   ```text
   /speckit-plan The spec is approved. Python 3.11 or later, FastAPI, Pydantic v2, SQLAlchemy 2.1 on SQLite; follow the existing patterns in src/cards/ and the constitution. Keep plan.md to one page. No new endpoint, table, or dependency unless a requirement needs one. Tests with pytest; no property-testing library.
   ```

8. **Both: review the design.** Open `.kiro/specs/card-freeze/design.md` in Kiro, and
   `specs/001-card-freeze/plan.md` and `data-model.md` in VS Code.

   **Good:**
   - Refusals are 409 problem details, each with its own code, through the existing conflict error in
     `domain/errors.py`; the decline stays a 200 with a new code.
   - `CardService` owns freeze and unfreeze and records the audit events.
   - One nullable column, no new table; the new rule sits after `card_must_be_open`.
   - Each **Constitution Check** PASS holds: refusals go through the existing conflict error,
     `CardService` records both audit events, and nothing in the design reads the time.
   - No migration script: the service creates its tables at startup.
   - The audit actions are `card.frozen` and `card.unfrozen`, with the freeze reason in each event's
     details.

## Compare the two

| | Kiro | Copilot + Spec Kit |
|---|---|---|
| Requirements | `requirements.md`: glossary, user stories, Easy Approach to Requirements Syntax ([EARS](#glossary)) criteria | `spec.md`: prioritized user stories, Given/When/Then, functional requirements ([FRs](#glossary)) FR-001…, success criteria |
| Clarifying | Kiro asks in an input card in the chat; you answer and it updates the spec | `/speckit-clarify` asks in a question card and writes **Clarifications** |
| Approving | the prompt that starts the design | the `/speckit-plan` prompt |
| Design | one `design.md` | `plan.md` with `research.md`, `data-model.md`, `contracts/`, `quickstart.md` |
| Conformance check | against `standards.md` steering, by review | the plan's **Constitution Check**, then review |
| Folder | `.kiro/specs/card-freeze/` | `specs/001-card-freeze/` |

## If Kiro does something different

- **It writes `design.md` before `requirements.md`.** Kiro's settings default to Design-First. Delete
  `.kiro/specs/card-freeze/` in the editor and send step 2 again, choosing Requirements-First.
- **It writes the design without stopping.** Delete `design.md` in the editor, review the requirements,
  then send step 6.
- **It proposes a shell command (`Set-Content`) that edits a spec file.** **Deny** it, then send:

  ```text
  Make that change with your file-editing tools, not a shell command, so I can review it.
  ```

- **Any other failure.** Reject the pending changes, open the same file in
  `kiro/completed/.kiro/specs/card-freeze/`, and paste its content into the file in `kiro/live/`.

## If Copilot does something different

- **`/speckit-specify` asks who may unfreeze.** Reply `Any caller for now`, and in step 5 send the
  CR-318 line without running `/speckit-clarify` first.
- **`/speckit-clarify` asks whether "caller" means the customer.** Type this in the card's free-text
  box and submit it:

  ```text
  Servicing agent, not the cardholder
  ```

  Then send the CR-318 line from step 5.
- **`/speckit-clarify` asks any other second question.** Type this in the card's free-text box and
  submit it:

  ```text
  done
  ```

  Then send the CR-318 line from step 5.
- **The spec lands in another folder.** In the Explorer, rename the folder to
  `specs/001-card-freeze`, and set `.specify/feature.json` to:

  ```json
  {
    "feature_directory": "specs/001-card-freeze"
  }
  ```

- **Any other failure.** **Undo** the edits, open the same file in
  `copilot/completed/specs/001-card-freeze/`, and paste its content into the file in `copilot/live/`.
  The completed folder holds `spec.md`, `plan.md`, and `data-model.md`; it omits the `research.md`,
  `contracts/`, `quickstart.md`, and `checklists/requirements.md` a live run writes.

## How it relates to the activity

In [Activity 02](../../activities/02-requirements-and-design/) students take CR-2048, the Payments
daily limit, through the same two stages in their own tool. They write each prompt from its parts.
Before reading the requirements, they list the boundary cases the change request implies and check the
draft against that list. Their design prompt also asks where the day's outbound total comes from.
Before reading the design, they work out which rejection a payment that breaks two rules gets, then
record, for each of six design checks, the design line that meets it and the ADR or code line that
confirms it. They record each approval in their notes before the next stage starts.

## Reference

- Concepts: [Module 02: Spec-Driven Development](../../docs/module-02-spec-driven-development/)
  (especially [The Four Stages and Their Approval Gates](../../docs/module-02-spec-driven-development/02-the-four-stages-and-approval-gates.md))
- Slides: [Requirements and Design](../../slides/md/02-Requirements-and-Design-Slides.md)
- Activity: [Activity 02](../../activities/02-requirements-and-design/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-311 on the Cards service.
- **EARS** (Easy Approach to Requirements Syntax): a pattern for requirements that pairs a condition with the system's response, such as WHEN … THE SYSTEM SHALL …; Kiro writes acceptance criteria this way.
- **FR** (functional requirement): a statement of what the system must do. Spec Kit numbers them FR-001, FR-002, and so on in `spec.md`.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course.
