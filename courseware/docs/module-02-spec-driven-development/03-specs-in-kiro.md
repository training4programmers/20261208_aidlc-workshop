# Specs in Kiro

## Introduction

Kiro builds the four stages into its spec workflow. A spec is a folder of Markdown documents under `.kiro/specs/`, and a Feature spec has an approval gate after each document: Kiro writes the requirements, waits for you, then writes the design from the approved requirements, and so on.

In [Demo 02](../../demos/02-requirements-and-design/) the instructor writes the `card-freeze` spec in Kiro beside the Spec Kit run. In [Activity 02](../../activities/02-requirements-and-design/), Kiro-track students write and approve the requirements and design for `daily-transfer-limit`.

---

## Kinds of Spec

| Kind | What it does | In this course |
|---|---|---|
| Feature spec, Requirements-First | Writes requirements, then a design from them, then tasks, with a gate after each | CR-2048 and CR-311 |
| Feature spec, Design-First | Starts from the technical design instead of the requirements | Not used |
| Bugfix spec | A spec for a defect rather than new behavior | Not used |
| Quick Spec | Writes all three documents in one pass, with no approval gates | The counter-example |

A change request made of business rules starts from requirements, so both course specs are Requirements-First Feature specs. Quick Spec gives you the same three files, but nobody approved the requirements before the design was built on them, so the files aren't a record of review.

---

## The Spec Folder

```text
.kiro/specs/daily-transfer-limit/
├── requirements.md    # introduction, glossary, user stories, EARS acceptance criteria
├── design.md          # overview, components, data, errors, conformance, testing strategy
├── tasks.md           # implementation tasks that cite requirements (Module 3)
└── .config.kiro       # written by Kiro, undocumented: the spec's id, kind, and workflow
```

Commit `.config.kiro` with the documents; the course's solution folders include it. For CR-2048 it records a Requirements-First Feature spec:

```json
{"specId": "6f1c2a90-4d3e-4b7a-9c21-8e5d0b2f7a14", "workflowType": "requirements-first", "specType": "feature"}
```

---

## Starting the Spec

Keep Kiro in **Supervised** mode (where the chat shows an Autopilot switch instead: off), so the files it writes wait for your review. Choose **Spec** in the chat pane, describe the feature in the prompt, and name the spec `daily-transfer-limit` there so the folder matches the course's solutions. Kiro's docs also start a spec from **+** under **Specs** in the Kiro panel; in IDE 1.6.42 that opens a one-line idea box that flattens a multi-line prompt and offers no choice of kind or workflow. Where Kiro asks for the kind of spec and the workflow, choose Feature (**Build a Feature** in some builds) and Requirements-First (**Requirements** in some builds). A setting can preselect the workflow, so if `design.md` appears before `requirements.md`, the default was Design-First: delete the spec folder and start again. The prompt carries the change request and the limits on what Kiro writes:

```text
Create a feature spec named daily-transfer-limit for CR-2048 from the change request below. Use
only the change request and this repository as sources. At most 6 requirements, each with a user
story and EARS acceptance criteria, including the boundary cases the rules name. Leave out
everything under "Out of scope". Don't answer the open question: list it at the end for the
product owner. Stop after requirements.md so I can review it.

<the text of CR-2048>
```

The cap keeps the review inside the time you have. Without one, a first draft tends to grow requirements for logging, notifications, and cases nobody asked for, and each one has to be read before it can be deleted. "At most 6" also pushes Kiro to group criteria under the business rules, which makes the mapping to the change request easy to check. The open-question instruction matters most, because a guessed answer would read like a decision, while a listed question is easy to see and take to the product owner.

---

## How Steering Feeds the Spec

The steering files from Module 1 are in `.kiro/steering/`: `product.md`, `tech.md`, and `structure.md` from Generate Steering Docs, plus `standards.md`, which points at the ADRs. Steering files with the default `always` inclusion go into every interaction, including writing a spec, and a `#[[file:path]]` reference brings the named file in with them:

```markdown
---
inclusion: always
---

- **Time** comes only from the injected `Clock`; every datetime is aware UTC. Never call
  `datetime.now()`, `utcnow()`, `date.today()`, or `time.time()` outside `clock.py`.
  #[[file:docs/adr/0004-injected-utc-clock.md]]
```

With the standards in context, Kiro's designs tend to reuse the service's existing structure, as the card-freeze design in Demo 02 reuses `CardService`, `CardStateConflict`, and `DEFAULT_RULES`. Steering lowers the chance of a nonconforming design without removing it, so the design review still checks each standard. Kiro also reads `AGENTS.md` when the repository has one.

---

## EARS Acceptance Criteria

Kiro writes acceptance criteria in **EARS** (Easy Approach to Requirements Syntax), a small set of sentence patterns. Each criterion names the system, one trigger or condition, and one required response:

| Pattern | Form | Example from the CR-2048 requirements |
|---|---|---|
| Ubiquitous | THE *system* SHALL *response* | THE Payments_Service SHALL hold a Daily_Limit for each tier in the Tier_Policy settings, with the defaults standard 500000, premium 2500000, and business 10000000 minor units. |
| Event-driven | WHEN *trigger*, THE *system* SHALL *response* | WHEN the Outbound_Total plus the payment amount equals the Daily_Limit, THE Payments_Service SHALL accept the payment if every other rule passes. |
| Unwanted behavior | IF *condition*, THEN THE *system* SHALL *response* | IF a payment is rejected because of the Daily_Limit, THEN THE Payments_Service SHALL store it as rejected with code `daily_outbound_limit_exceeded` and record a `payment.rejected` audit event. |
| State-driven | WHILE *state*, THE *system* SHALL *response* | Not needed for CR-2048 |
| Optional feature | WHERE *feature is included*, THE *system* SHALL *response* | Not needed for CR-2048 |

The capitalized names with underscores (`Payments_Service`, `Debtor_Account`, `Daily_Limit`) are glossary terms that Kiro defines near the top of `requirements.md` and then uses with one meaning throughout:

```markdown
- **Debtor_Account**: the account a payment is sent from.
- **Daily_Limit**: a tier's daily outbound limit, in minor units of the account's currency.
```

A criterion in EARS form has one condition you can set up in a test and one response you can assert, so vague wording stands out: "THE system SHALL handle limits appropriately" fits the grammar but names no response a test could check. The numbers on the criteria (2.1, 2.2) are the requirement IDs the later stages cite, such as `(Req 2, 4.2)` in a row of the design and `_Requirements: 2.1, 2.2_` under a task.

---

## Reviewing a Document Before Moving On

When Kiro stops after `requirements.md`, review it before it continues to the design:

1. Read it against the change request and the requirements checklist in [Reviewing Requirements and Design](05-reviewing-requirements-and-design.md).
2. Fix small problems in the editor yourself: a wrong default, a missing boundary, a term used two ways.
3. For a passage that needs rewriting, leave a Markdown Review comment on it, which ties the request to the text it's about, or name the criterion in chat with the check it fails and the change you want. For a vague refusal criterion in the card-freeze spec:

   ```text
   Rewrite 4.1: "THE Cards_Service SHALL handle invalid states appropriately" names no outcome.
   Make it one criterion per refusal, each with its 409 code: card_closed, card_already_frozen,
   card_not_frozen. Change nothing else in requirements.md.
   ```

4. Read every revision, then record the approval as described in [The Four Stages and Their Approval Gates](02-the-four-stages-and-approval-gates.md): in a team, commit and push the file and comment on the issue; in the labs, add an **Approved** line to your notes.
5. Let Kiro continue to `design.md`, and review it the same way with the design checklist.

Next to the option to proceed to the design, Kiro can offer **Analyze Requirements**, an optional check of `requirements.md` for inconsistencies, ambiguities, unstated assumptions, and missing edge cases. Run it before you approve if you want a second reader; its findings are input to your review, triaged like any other AI finding.

The design gets a cap of its own, given the same way:

```text
The requirements are approved. Write design.md, at most one page. Follow the existing patterns in
src/payments/ and the standards in steering. Name each component you change and the requirement
numbers it serves. No new endpoint, table, or dependency unless a requirement needs one. For
testing, name the test files and cases and use pytest.mark.parametrize; no property-testing
library and no Correctness Properties section.
```

Look for a section that states conformance with each standard, so the reviewer can check each claim against the ADR it names. The design in Activity 02's Kiro solution ends with one:

```markdown
## Conformance

- ADR 0001: the limit and the total are integers in minor units, named `_minor`.
- ADR 0002: no new error handling; the problem `type` derives from the code.
- ADR 0003: the existing `payment.rejected` event records the rejection.
- ADR 0004: the day is computed from `clock.now()`; no `datetime.now()` outside `clock.py`.
- No new dependency.
```

---

## Summary

- A Requirements-First Feature spec writes `requirements.md`, `design.md`, and `tasks.md` in turn, with a gate after each; Quick Spec writes all three without gates and is the counter-example.
- The spec lives in `.kiro/specs/<name>/`; commit `.config.kiro` with the documents.
- Steering with `always` inclusion, including `standards.md` and its `#[[file:…]]` references to the ADRs, is in context while Kiro writes the spec; the review still checks conformance.
- EARS criteria have one trigger or condition and one response, use glossary terms, and carry the numbers that the design and tasks cite.
- Cap the output in the prompt, and tell Kiro to list open questions rather than answer them.
- Before moving on, edit directly or with Markdown Review comments, read every revision, and record the approval: a comment citing the pushed commit in a team, an **Approved** line in your notes in the labs.
