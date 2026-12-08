# Failure Modes: Hallucination, Non-Determinism, and Context Limits

## Introduction

Most wrong answers from a coding assistant fall into three families. **Hallucination** is a confident statement that isn't true. **Non-determinism** means the same question can get different answers. **Context limits** mean the model sees only part of your repository for any one request. All three follow from how language models generate text, and checking answers against the code catches them.

[Demo 01](../../demos/01-orient-the-assistant/) and [Activity 01](../../activities/01-orient-the-assistant/) put all three in front of you: you ask the assistant how a service works, check each answer against the code, and ask one question a second time in a fresh session.

---

## How a Model Produces an Answer

A large language model generates text one **token** at a time (a token is a short chunk of text, often a word or part of one). At each step it picks a likely next token given everything in its **context window**: the instructions, the files and tool results it has been given, the conversation so far, and your prompt. The tool usually **samples** from the likely candidates instead of always taking the top one.

Two consequences follow: the model produces plausible text, which overlaps with correct text most of the time but not always; and because of sampling, plus differences in what each session reads, the same prompt can produce a different answer on another run.

---

## Hallucination

A hallucination reads like a correct answer: same tone, same detail, sometimes a citation. Three forms show up in codebase work.

### Invented APIs

Asked how to turn a user-entered amount such as `"125.00"` into minor units, an assistant may write:

```python
from payments.domain.money import to_minor

amount_minor = to_minor("125.00", "USD")
# ImportError: cannot import name 'to_minor' from 'payments.domain.money'
```

`domain/money.py` defines `format_minor` and `SUPPORTED_CURRENCIES` and nothing else. The invented name fits the module's naming pattern, which is why it's convincing. The same happens with test helpers: `tests/support.py` provides `FrozenClock` and `payment_body()`, and a generated test may call a `make_account()` fixture that doesn't exist. Running `.venv\Scripts\python -m pytest` catches these at import or collection time. Invented configuration keys, command-line flags, and library options are harder, because nothing fails until someone runs them.

### Invented facts about the codebase

An assistant that hasn't found the answer in the code tends to describe what services like this one usually do. Asked what happens after a payment is rejected, it may say the service notifies the customer or retries later. The Payments service does neither: a rejection is stored with its code and detail, audited, and returned as a problem response. A search settles it in seconds: the editor's search (**Ctrl+Shift+F**) for `notif`, with `src` under **files to include**, finds nothing, because nothing in the service sends notifications.

### Confident misreadings

The assistant reads the right file and draws the wrong conclusion. Two Payments examples:

- **The rules order.** Asked which rejection a caller sees when a payment is both over the tier's per-payment maximum and larger than the balance, an assistant may answer `insufficient_funds`. `DEFAULT_RULES` in `services/payment_rules.py` runs the tier-maximum rule before the funds rule and the first violation wins, so the caller sees `amount_over_tier_maximum`. `tests/test_payment_rules.py::test_the_first_failing_rule_wins` pins that behavior.
- **A configuration doc.** Asked how to raise only the premium tier's maximum, an assistant may suggest setting `PAYMENTS_TIERS` to a JSON object with one entry for `premium`. The setting replaces the whole tier table (the `config.py` docstring says so, and the README says the object must include every tier), so payments from standard and business accounts would then fail in `Settings.policy_for`, which raises `LookupError` for a tier that isn't configured.

Misreadings are the most expensive form, because the answer cites a real file and sounds checked.

---

## Non-Determinism

The same prompt can produce different answers for several reasons: sampling, a different set of files read during the session, different open editors or history, and, with **Auto** model selection, possibly a different model.

Two habits follow:

- **One answer, good or bad, says little about the next run.** The activity READMEs describe outcomes (**Expected:**) instead of exact output for this reason.
- **Ask again in a fresh session as a check.** A new chat in Copilot, or a new session in Kiro, starts without the earlier answer in its history, provided memory is off. Kiro's **Memory** setting defaults to **Don't use**. **Copilot Memory** is governed by your organization's policy and by your personal **Copilot Memory** setting on GitHub.com (**Don't use memories** turns it off), and organization seats allow repository memory unless an owner restricts it. With memory on, a new session can start with what earlier sessions stored, so its answer isn't an independent check. Asking again in the same session tends to get the first answer repeated, or flipped as soon as you push back, neither of which tells you much. If two fresh sessions agree and cite the same code, your confidence can go up. If they disagree, at least one is wrong, and comparing what each session read shows you where to look.

Record both answers and the files each one cited. Activity 01 asks you to do this for one question.

---

## Context Limits

For each request, the model sees only what's in its context window, and nothing else in your repository affects that answer. The model also keeps no memory between requests: a chat seems to remember because the tool resends the earlier turns each time.

Context windows are large but finite, and three mechanisms decide what fills them:

- **Instruction files** load on every request (Kiro steering, Copilot's `.github/copilot-instructions.md`, `AGENTS.md`); [Chapter 05](05-orienting-an-assistant-in-an-existing-codebase.md) covers them.
- **Retrieval**: the agent searches the repository and reads the files it judges relevant. If it chooses badly, the answer is built on the wrong files.
- **Compaction**: when a long session fills the window, the tool summarizes earlier turns to make room, and details from those turns can be lost.

The practical failure is an answer about something the agent never opened. Ask whether rejected payments are audited in a session that has read only `services/payment_rules.py`, and you may hear that only completed payments create audit events, since a rejection doesn't move money. ADR 0003 says every state change, including a rejection, is audited in the same transaction, `PaymentService.submit` records `payment.rejected`, and `tests/test_audit_api.py::test_completed_and_rejected_payments_are_audited` checks it; the session opened none of the three.

To see what an answer was built on:

- **Copilot:** expand the collapsed **Completed *n* steps** line at the top of the response, which lists the files Copilot read and the searches it ran.
- **Kiro:** watch the files the agent reads during the session, and attach the files or folders you know matter as context.
- **Both:** ask for citations, and treat any statement without one as unverified.

An answer built only from prose documents summarizes those documents, and any document can drift from the code; when a document and the code disagree, trust the code.

---

## Verify Claims with Evidence

The habit that handles all three failure modes is the same: every claim you'll rely on gets evidence you opened yourself. For behavior, the code and the tests that pin it are the authority; ADRs and docs state what was intended; the assistant's answer is a lead to follow.

Ask for evidence up front:

```text
Answer from the source code and tests only. For each statement, cite the file and line numbers.
If you didn't read a file, say so instead of describing it.
```

Then check each claim with the cheapest evidence that settles it:

```powershell
.venv\Scripts\python -m pytest tests/test_payment_rules.py -k first_failing_rule   # 1 passed; the rest deselected
.venv\Scripts\python -m pytest tests/test_audit_api.py -k completed_and_rejected   # 1 passed; the rest deselected
```

For the invented import, the editor's search for `def to_minor` in `src/payments/domain` finds nothing; only `format_minor` exists.

Keep the results in a table as you go:

| Claim | Evidence opened | Verdict |
|---|---|---|
| A payment over the tier maximum and the balance is rejected as `insufficient_funds` | `DEFAULT_RULES` in `payment_rules.py`; `test_the_first_failing_rule_wins` | Wrong: `amount_over_tier_maximum` |
| `domain.money.to_minor` parses amounts | `domain/money.py` | Wrong: no such function |
| Rejected payments aren't audited | ADR 0003; `PaymentService.submit`; `test_completed_and_rejected_payments_are_audited` | Wrong |
| Amounts are integers in minor units | ADR 0001; `test_amounts_are_never_floats_or_decimals` | Correct |

A row marked **Wrong** is useful output: it tells you which context the assistant lacked, and often what belongs in an instruction file so the next session gets it right.

---

## Summary

- Models generate plausible tokens from what's in their context window, so they can be fluent and wrong, and they can answer differently each run.
- **Hallucination** shows up as invented APIs, invented facts about the codebase, and confident misreadings of code or docs; tests and a quick search catch most of it.
- **Non-determinism** means one answer proves little; ask again in a **fresh session**, with memory off in either tool, and compare the answers and the files each one cited.
- **Context limits** mean the agent knows only what it read: instruction files, what retrieval found, and what survived compaction. Check the files in Copilot's **Completed *n* steps** line or the files Kiro read before trusting an answer.
- Verify every claim you'll rely on with **evidence you opened**: a test, the code, an ADR, or the CHANGELOG, and record the verdict.
