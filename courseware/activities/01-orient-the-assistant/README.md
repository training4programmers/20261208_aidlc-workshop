# Activity 01: Orient the Assistant

## Objective

Ask your assistant how the Payments service works and check every answer against the code, then give
it context files (Kiro steering, or Copilot instructions and a Spec Kit constitution), correct them,
and ask again. You finish with corrected context files, a fix to any project document you find
wrong, and a verification table in `notes/01-orientation.md`.

## Prerequisites

- Block 0 is done: the class files are extracted to `$HOME\aidlc-class`, and your tool is signed in.
- Reading: Module 01's [Failure Modes](../../docs/module-01-from-sdlc-to-aidlc/03-failure-modes.md) and
  [Orienting an Assistant in an Existing Codebase](../../docs/module-01-from-sdlc-to-aidlc/05-orienting-an-assistant-in-an-existing-codebase.md).

## Skills Practiced

- Checking your account, plan, model, and permission mode before you prompt
- Writing questions about the behavior a change depends on, and recording claims with evidence
- Generating repository context files and correcting them against the code
- Asking again in a fresh session and comparing what each answer read

## The questions

In Task 2 you ask your assistant these three questions, plus two of your own. Yours are about behavior
that the business rules of [CR-2048](../02-requirements-and-design/README.md#the-change-request), the
change request ([CR](#glossary)) you implement for the rest of the day, depend on: what the code does today, settled by
a file or a test.

1. What does a retry with the same Idempotency-Key and the same body return: status code, body, and
   headers?
2. Can two different accounts use the same idempotency key?
3. How are amounts represented, and where does the code get the current time?

## Choose your track

| Track | Instructions | One good answer |
|---|---|---|
| Kiro | [README-kiro.md](README-kiro.md) | [kiro/solution/](kiro/solution/) |
| GitHub Copilot + Spec Kit | [README-copilot.md](README-copilot.md) | [copilot/solution/](copilot/solution/) |

## Requirements

- [ ] `notes/01-orientation.md` ends with a governance check: sign-in, memory setting, model, mode,
  what went into prompts, and credits used.
- [ ] The notes have five questions, two of them yours, each with the answer, the evidence you
  checked, and a verdict.
- [ ] The context files match the code wherever you checked, and state one rule of yours that no architecture decision
  record ([ADR](#glossary)) states.
- [ ] One question was asked again in a fresh session after the corrections, with the answers
  compared.
- [ ] Any project document you found contradicting the code is fixed.

## Reference

- Concepts: [Module 01](../../docs/module-01-from-sdlc-to-aidlc/), From Software Development Lifecycle
  ([SDLC](#glossary)) to AI-Driven Development Lifecycle ([AIDLC](#glossary)); especially
  [Orienting an Assistant in an Existing Codebase](../../docs/module-01-from-sdlc-to-aidlc/05-orienting-an-assistant-in-an-existing-codebase.md)
  and [Governance](../../docs/module-01-from-sdlc-to-aidlc/06-governance-prompts-permissions-models-and-context.md)
- Worked example: [Demo 01](../../demos/01-orient-the-assistant/)
- Slides: [From SDLC to AIDLC](../../slides/md/01-From-SDLC-to-AIDLC-Slides.md)

## Glossary

- **ADR** (architecture decision record): a short document that records one architecture decision, its reasons, and its consequences. The lab services keep theirs in `docs/adr/`.
- **AI** (artificial intelligence): software that does work that normally takes human judgment; here, the models behind Kiro and GitHub Copilot.
- **AIDLC** (AI-Driven Development Lifecycle): this course's method, which takes one change request through requirements, design, tasks, and implementation with an AI assistant, with a human approval between stages.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **SDLC** (software development lifecycle): the stages software work moves through, such as requirements, design, implementation, testing, review, and release.
