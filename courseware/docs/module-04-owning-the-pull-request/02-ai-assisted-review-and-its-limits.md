# AI-Assisted Review and Its Limits

## Introduction

After your own review, the assistant can read the change a second time. It reads a whole diff in seconds, checks it against a spec you attach, and points at things a tired reader skims past. It also reports problems the code doesn't have and misses some it does, stated with the same confidence, so every finding it returns needs a verdict from you before anything changes.

In [Demo 04](../../demos/04-own-the-pull-request/) the instructor runs an AI review of the card-freeze change in both tools and triages what comes back, and in [Activity 04](../../activities/04-own-the-pull-request/) you run the same review on a teammate's pull request for CR-2048, kept in the `review/` folder, and record each finding and your verdict in `notes/04-pr-review.md`.

---

## The Assistant as a Second Reader

Run the AI review after your own, so your reading isn't anchored on its findings and you can tell which of them are new. Start a fresh chat session, so the conversation in which the code was written doesn't shape the review, and keep the assistant read-only: you want findings you can check, not another round of edits you haven't reviewed.

### Kiro

Open a new chat in **Supervised** mode and give Kiro the change. In a team's repository, ask it to run `git diff main...cr-2048-daily-limit` (a read-only command; approve it when asked); `#Git Diff` references the working-tree diff, which may not include work already committed on the branch. Add the three spec files from `.kiro/specs/daily-transfer-limit/`, and the `docs/adr/` folder as context.

**Kiro reviewer** (in preview since IDE 1.6.8, on paid plans) reviews a branch's changes before you push or open a pull request, and its GitHub Action reviews pull requests. It stays off until the `kiroAgent.codeReview.enabled` setting is on. During the preview it runs on one fixed model whatever your organization's approved list says, and administrators can't turn it off, so check your organization's policy before you turn it on. The lab folders have no Git history, so in Activity 04 the AI review is a chat review whose prompt names the two files in `review/` (the teammate's description and diff).

### Copilot + Spec Kit

Use Copilot Chat with the **Ask** agent, which answers without editing files. Give it the change, by pasting the output of `git diff main...cr-2048-daily-limit`, attaching the changed files, or naming them in the prompt as the lab does (the files in `review/`), plus `spec.md`, `plan.md`, and `tasks.md` from `specs/001-daily-transfer-limit/` and the constitution, `.specify/memory/constitution.md`. After you open the pull request you can also request **Copilot code review** on it, where your seat and the repository allow it, at an effort level: Lite, Balanced (the default), Max, or Adaptive, which chooses among the other three (Adaptive is in preview). Each review uses AI Credits and GitHub Actions minutes. Its comments appear on the pull request and get the same triage as the chat findings.

### Check what it can see

In either tool, ask the assistant to list the files in the change before it reviews anything. A review that read only some of the files doesn't say so, so compare its file list with `git diff --stat main...cr-2048-daily-limit` (in the lab, with the `diff --git` lines in `review/cr-2048.diff`) before you trust it.

---

## Ask for Evidence with Every Finding

A verdict such as "looks good" or "there may be edge-case issues" gives you nothing to check. A finding that names a file, a line, the requirement or ADR it concerns, and the code that shows the problem takes a minute to confirm or reject. Put that format in the prompt:

```text
Review the change on this branch against the attached requirements, design, and tasks, and
against the decisions in docs/adr/. First list the files you can see in the change.

For each finding give: the file and line, the requirement or ADR it concerns, the code that
shows the problem, and how serious it is. Say which findings you read in the code and which
you're inferring. If you can't point to a line, leave the finding out.

Don't change any files.
```

Then open every cited line yourself. A finding can name a real file and a real line that doesn't say what the finding claims. An empty list is no evidence either way: it means the assistant didn't find anything in what it read.

---

## Triage Every Finding

Give each finding one of four verdicts, and act on the verdict:

| Verdict | Action |
|---|---|
| Real and in scope | Fix it now (in a team, as its own commit on the branch), re-run the checks, and note it in the self-review |
| Real and out of scope | Open a follow-up change request and name the limitation in the pull request description |
| Wrong | Change nothing, and record why, citing the spec, an ADR, or the code |
| Style or preference | Optional: take it if it's cheap and matches the project's conventions |

For a wrong finding, record the requirement, ADR, or line that contradicts it. The human reviewer, or the next AI review, is likely to raise the same point, and the note shows it was considered and settled.

### The CR-311 findings

An AI review of Demo 04's card-freeze change can return findings like these:

| Finding | Verdict | Action |
|---|---|---|
| Any caller can unfreeze a card frozen for suspected fraud | Real, and out of scope: the product owner's clarification leaves fraud-only unfreeze to a later change | Follow-up CR-318; named in the pull request |
| Return 403 for a frozen card's authorization | Wrong: ADR 0002 makes every authorization decision a 200, with `approved: false` and a decline code | None |
| The decline could tell the merchant why the card was frozen | Wrong: the authorization response carries only the decline reason "The card is frozen." from `DECLINE_REASONS`; the freeze reason appears only on the card resource, which the merchant never sees | None |
| `FREEZE_REASONS` in `card_service.py` repeats the reasons in `FreezeRequest` | Style or preference: the schema rejects an unknown reason with a 400, and the set guards callers that skip the API | None |

The unfreeze finding shows why "out of scope" is a verdict about the change request, separate from whether the problem exists. Any caller can lift a freeze set for suspected fraud. Restricting that needs a rule about who may unfreeze, with its own approval, and the product owner has already assigned it to CR-318, so the pull request names it as a known limitation.

---

## Where AI Review Falls Short

### It knows your business rules only when the spec states them

A 403 is the usual answer to a refused request in a web API, and it's wrong in the Cards service, where ADR 0002 makes every authorization decision a 200 so the gateway never treats a decline as a failure to retry. An assistant applies what's typical in the code it learned from unless the context says otherwise. A rule that exists only in a product owner's head, or in a meeting nobody wrote up, is a rule the review can't check; that's one reason the method writes the clarification answers into the spec.

### It repeats what's in context

A review is as current as what the assistant reads. If a steering file, the instructions, the constitution, or a doc in context is out of date, the assistant reviews against it, and if the spec is wrong, it confirms that the code matches a wrong spec. It also follows your framing: a prompt that says "I think the rule order is wrong" draws agreement more often than a neutral question does. Ask neutral questions, and attach the approved artifacts instead of describing them from memory.

Because the assistant reads the diff and every file you attach, text inside them can steer the review. [Governance: Mandatory Review, Prompt Injection, and Permissions](05-governance-review-prompt-injection-and-permissions.md) works through an example.

### It can be confidently wrong

The unfreeze finding and the freeze-reason finding arrive in the same tone, and only one is right, so judge each finding by the line it cites, whatever its tone. Two sessions over the same diff also return different lists, and a second run can raise points you already settled.

### It misses cross-cutting concerns

A diff shows the lines that changed. Problems that sit between requests or outside the changed lines are harder to see: two requests interleaving, a transaction boundary in a caller the diff doesn't touch, behavior under load, a migration's effect on existing rows, or another system that parses the rejection detail. In CR-311 that means the existing cards that gain a null `frozen_reason`, and a card network gateway that receives a decline code it hasn't seen before. One session may raise them and another may not, so cross-cutting concerns stay on your own checklist and on the human reviewer's.

### It doesn't replace the approving review

An assistant can't be accountable for a merge, and it doesn't know what your team agreed last week. The approving review comes from a person who understands the change, and the findings of Copilot code review, Kiro reviewer, and a chat review in either tool are input to the author and to that person.

On GitHub, an administrator can turn on **Copilot approvals** (off by default) for an enterprise, an organization, or a repository; Copilot code review can then approve a pull request, and its approval counts toward the required approvals until a new commit dismisses it. Whether an AI approval counts is therefore your organization's decision, written in its settings. A team whose policy requires a person to approve every merge keeps Copilot approvals off, or limits them to file paths that need no human review, which the repository setting allows.

---

## Reviewing Someone Else's Pull Request

When you review a teammate's pull request, judge it as you judged your own change: against the approved spec and the ADRs, with the six self-review checks, and with the AI review as a second reader. Check every claim and ticked box in the description against the diff. Then sort each problem by what it means for the merge:

| Problem | What you write |
|---|---|
| Real, and the pull request shouldn't merge with it | A comment that requests a change |
| Real, but outside the change request | A comment that names a follow-up change request, marked as not blocking |
| Wrong (an AI finding the spec, an ADR, or the code contradicts) | No comment; record why, with the evidence |
| A matter of style | An optional comment, marked as not blocking |

Each comment names the file and line, the requirement or ADR, and the change you ask for, so the author can act on it without asking what you meant. On a CR-311 pull request that answered a freeze of a closed card with the wrong code, the comments could read:

```markdown
`src/cards/services/card_service.py`, line 101 (blocking): freezing a closed card returns 409
`card_already_frozen`. Requirement 4.1 asks for 409 `card_closed`. Check for a closed card first
and raise `card_closed`.

Not blocking: any caller can unfreeze a card frozen for suspected fraud; that's follow-up CR-318.
```

GitHub's review form ends with a choice of three: **Comment** submits the comments without a verdict, **Approve** says the pull request can merge as it is, and **Request changes** says it can't until the blocking comments are resolved. The verdict follows from the comments: request changes while any comment blocks, and approve when none does, even with follow-up and style comments open. Where a ruleset requires approving reviews, a review that requests changes blocks the merge until that reviewer approves or the review is dismissed. When the author pushes fixes, review the new commits and submit a new verdict. In Activity 04 the comments and the verdict go in `notes/04-pr-review.md`.

---

## Summary

- Run the AI review after your own, in a fresh session that changes nothing: Kiro chat over the change (`git diff main...<branch>`, or, in the lab, the files in `review/`) and the spec, or Copilot Chat in Ask with the changed files and the spec, plus Copilot code review on the pull request where your seat and repo allow it, or Kiro reviewer (in preview) where your organization's policy allows it.
- Check which files the assistant can see, and ask for findings with a file, a line, the requirement or ADR, and the code as evidence.
- Triage every finding: fix what's real and in scope, open a follow-up for what's real and out of scope, record why a wrong finding is wrong, and treat style as optional.
- In the CR-311 example, a real but out-of-scope unfreeze gap (CR-318) arrives alongside a wrong 403 suggestion and a wrong claim about the freeze reason, all stated with the same confidence.
- AI review knows only the rules in its context, repeats stale or framed context, misses cross-cutting concerns, and doesn't replace the approving human review; where policy requires a person, keep Copilot approvals off.
- On someone else's pull request, write each comment with the file and line, the requirement or ADR, and the change you ask for, mark follow-ups and style as not blocking, and request changes while any comment blocks; approve when none does.
