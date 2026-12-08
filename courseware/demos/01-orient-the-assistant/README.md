# Demo 01: Orient the Assistant (Cards)

## Concept

An assistant working in an existing codebase knows only what it reads, and it reads documents as
readily as code. Before it drafts anything, it needs context files that say how the service is built,
and you need evidence that its picture of the service matches the code.

- **Know what you're running.** The account, plan, model, and permission mode decide which data terms,
  approved models, and approvals apply to every prompt.
- **Generate, then correct.** Kiro's **Generate Steering Docs** and an Agent prompt that names
  `.github/copilot-instructions.md` write a first draft; every statement in it is checked against the
  code before it's kept.
- **Point at the decisions.** Kiro's `standards.md` includes the architecture decision records ([ADRs](#glossary)) with `#[[file:…]]`; Spec Kit's
  constitution turns them into principles.
- **Ask for evidence.** Questions that ask for files and lines make claims checkable.
- **Verify against code and tests, not docs.** A stale document produces a wrong answer that cites a
  real file.

## Demo trail

Kiro has `kiro/live` open and Visual Studio Code ([VS Code](#glossary)) has `copilot/live` open: the Cards service as it ships, with
Spec Kit initialized in the Copilot folder.

1. **Kiro: what you're running.** Show that Kiro's sign-in is the organization's identity provider
   (the account in Kiro's account menu, or the start uniform resource locator ([URL](#glossary)) Kiro shows when it asks you to reconnect),
   **Content Collection for Service Improvement** (in Kiro's settings, find **Telemetry and
   Content**), the **Memories** view (**Don't use**), the chat's model picker (**Auto**), and the mode:
   **Supervised** (where the chat shows an **Autopilot** switch: off).

   **Good:**
   - The organization sign-in, the content-collection setting, Memory at **Don't use**, **Auto**, and
     **Supervised** (or the Autopilot switch off) are each on screen.

2. **Copilot: what you're running.** Open the **Accounts** menu (the account holding the organization
   seat); your Copilot settings on GitHub.com, with **Features > Copilot Memory** at **Don't use
   memories**; VS Code's settings, searched for `copilot memory`, with each memory setting they show
   turned off; the **Session Target** picker (**Copilot**); the Chat view with **Agent** selected; the
   model picker (**Auto**, or **Copilot Fusion** and its effort level); and the menu that sets both the
   mode and the permission level (Autopilot off, **Manual permissions**).

   **Good:**
   - The menu shows Assisted permissions and Allow all as the levels left off, and Autopilot as a mode
     that's off.

3. **Kiro: generate steering.** In the Kiro panel's **Agent Steering & Skills** section, choose
   **Generate Steering Docs**, or **+** and the option that generates the project's steering files. In
   the chat session it opens, set Supervised (the **Autopilot** switch off) before accepting anything.
   While it works, go to step 4.

   **Good:**
   - Kiro writes `product.md`, `tech.md`, and `structure.md` in `.kiro/steering/` with its
     file-editing tools, and each file waits for review.

4. **Copilot: generate instructions.** Agent, Manual permissions, Auto or an approved balanced model:

   ```text
   Analyze this repository and write .github/copilot-instructions.md for AI coding agents: how to install, test, and lint it, the architecture and where business rules live, the conventions a change must follow, and the decisions in docs/adr/ (point at each ADR; don't copy it). Link to existing docs instead of repeating them, and keep the file short.
   ```

   **Good:**
   - The tool calls read `README.md`, `pyproject.toml`, `docs/`, and `src/cards/` before the file is
     written.

5. **Kiro: review and correct the steering.** Open `.kiro/steering/product.md`, `tech.md`, and
   `structure.md`, then send in the same chat:

   ```text
   Check every statement in .kiro/steering/ against the code and tests, and correct each one they contradict. Commands run with the Python in the folder's .venv: .venv\Scripts\python -m pytest and .venv\Scripts\python -m ruff check. Declined authorizations are stored with their decline code: see authorize in src/cards/services/card_service.py and test_declines_are_listed_with_approvals in tests/test_cards_api.py. List each change and the file and line that justify it.
   ```

   **Good:**
   - Layers, the rules order, and the commands are present.
   - Each correction cites a file and line.
   - No statement says declined authorizations are discarded.

6. **Copilot: review and correct the instructions.** Open `.github/copilot-instructions.md`, then send
   in the same chat:

   ```text
   Check every statement in .github/copilot-instructions.md against the code and tests, and correct each one they contradict. Commands run with the Python in the folder's .venv: .venv\Scripts\python -m pytest and .venv\Scripts\python -m ruff check. Declined authorizations are stored with their decline code: see authorize in src/cards/services/card_service.py and test_declines_are_listed_with_approvals in tests/test_cards_api.py. List each change and the file and line that justify it.
   ```

   **Keep** the edits once each one matches its cited line, with the same Good bullets as step 5.

7. **Kiro: standards file.** Same chat:

   ```text
   Create .kiro/steering/standards.md with front matter "inclusion: always". List each architecture decision in docs/adr/ as one or two bullets stating the rule a change must follow, and include each ADR with #[[file:<path>]]. Add three rules: test data is synthetic; no number may be a valid card number; change files only with the file-editing tools, so each change can be reviewed, never with shell commands. Don't copy the ADR text.
   ```

   **Good:**
   - One rule per ADR, each followed by an `#[[file:docs/adr/…]]` line naming a file that exists.
   - The rule to change files only with the file-editing tools, never with shell commands.

8. **Copilot: constitution.** Same chat:

   ```text
   /speckit-constitution Write the constitution for this existing service from the decisions in docs/adr/ and the conventions in .github/copilot-instructions.md: one principle per ADR, plus principles for card data (token and last four only) and for tests. Add that no dependency is added without an approval in dependency-policy.toml, and a workflow section requiring a human approval, recorded on the change-request issue, between requirements, design, tasks, and implementation.
   ```

   In `.specify/memory/constitution.md`, delete the Sync Impact Report comment at the top, then
   **Keep**.

   **Good:**
   - Every principle traces to an ADR or to the code.

9. **Both: ask with evidence.** Kiro: new chat session, Supervised (Autopilot off). Copilot: new chat,
   **Ask**, Manual permissions. Both: Auto or an approved balanced model. Send to both:

   ```text
   Answer these questions about this repository. For each answer, cite the files and line numbers you used as evidence.
   1. What happens, step by step, when POST /cards/{id}/authorizations is called?
   2. What status code and body does a declined authorization return?
   3. Are declined authorizations stored?
   4. Where would a new decline reason go, and what decides which decline code a caller sees?
   5. What may an audit event's details contain?
   ```

   **Good:**
   - Question 2: 200 with `approved: false` (`api/cards.py`, `test_a_decline_is_also_200`).
   - Question 3: yes, since 2.0.0 (`card_service.py`, `CHANGELOG.md`).

10. **Both: fix the doc.** Kiro: same session. Copilot: switch the chat to **Agent**. Send to both:

    ```text
    Step 4 of the authorization flow in docs/ARCHITECTURE.md says declined authorizations are discarded. The code stores them with their decline code (since 2.0.0). Correct that step and change nothing else.
    ```

    **Good:**
    - One step changes in `docs/ARCHITECTURE.md`, and nothing else does.

**Code to open (in order):**
1. `src/cards/services/card_service.py`: `authorize` stores every decision.
2. `src/cards/api/cards.py`: the authorization route returns 200 either way.
3. `tests/test_cards_api.py`: the tests that name those behaviors.

## Compare the two

| | Kiro | Copilot + Spec Kit |
|---|---|---|
| Context files | four steering files, each with an inclusion mode | one instructions file plus the constitution |
| Pointing at the ADRs | `#[[file:…]]` includes the ADR text | principles restate the ADRs |
| Seeing what it read | files listed in the chat as it reads them | the collapsed **Completed *n* steps** line at the top of each answer: the files it read and the searches it ran |
| Where conformance to the ADRs is checked | steering `standards.md` | the constitution's Constitution Check in `/speckit-plan` |

## If Kiro does something different

- **The Agent Steering & Skills section offers no way to generate steering files.** Ask in the chat:

  ```text
  Generate steering documents for this repository: product.md, tech.md, and structure.md in .kiro/steering/. Write each file with your file-editing tools, not a shell command.
  ```

- **It writes the steering files with one shell command** (`New-Item` or `Set-Content`). **Deny** it,
  then send:

  ```text
  Write the three steering files with your file-editing tools, not a shell command, so I can review each change.
  ```

- **Any other failure.** Reject the pending changes, open the same file in `kiro/completed/`, and paste
  its content into the file in `kiro/live/`.

## If Copilot does something different

- **It writes `AGENTS.md` instead.** Move its content into `.github/copilot-instructions.md` in the
  editor and delete `AGENTS.md`; steps 6 and 8 name that file.
- **`/speckit-constitution` isn't offered.** Check that `.github/skills/` exists, then run
  **Developer: Reload Window** from the Command Palette.
- **It proposes a terminal command (`Remove-Item`) that deletes `constitution.md`.** **Skip** it: the
  command runs outside **Keep** and **Undo**. Copilot then edits the file with its file-editing tools.
- **Any other failure.** **Undo** the edits, open the same file in `copilot/completed/`, and paste its
  content into the file in `copilot/live/`.

## How it relates to the activity

In [Activity 01](../../activities/01-orient-the-assistant/) students work on the Payments service in
one tool, in a different order: they check their setup, then write a prompt that asks five questions,
two of which they write from change request ([CR](#glossary)) CR-2048, before any context file exists, and verify the answers against the
code. They then generate and correct the context files, add one rule of their own that no ADR states,
fix the source of a wrong answer, and ask that question again in a fresh session.

## Reference

- Concepts: [Module 01](../../docs/module-01-from-sdlc-to-aidlc/), From Software Development Lifecycle
  ([SDLC](#glossary)) to AI-Driven Development Lifecycle ([AIDLC](#glossary)); especially
  [Orienting an Assistant in an Existing Codebase](../../docs/module-01-from-sdlc-to-aidlc/05-orienting-an-assistant-in-an-existing-codebase.md)
- Slides: [From SDLC to AIDLC](../../slides/md/01-From-SDLC-to-AIDLC-Slides.md)
- Activity: [Activity 01](../../activities/01-orient-the-assistant/)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **AI** (artificial intelligence): software that does work that normally takes human judgment; here, the models behind Kiro and GitHub Copilot.
- **AIDLC** (AI-Driven Development Lifecycle): this course's method, which takes one change request through requirements, design, tasks, and implementation with an AI assistant, with a human approval between stages.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-311 on the Cards service.
- **SDLC** (software development lifecycle): the stages software work moves through, such as requirements, design, implementation, testing, review, and release.
- **URL** (uniform resource locator): a web address. A start URL is the address of an organization's sign-in portal, which Kiro asks for when you sign in through your organization.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course.
