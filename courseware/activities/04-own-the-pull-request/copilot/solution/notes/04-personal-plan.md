# Activity 04: My plan for the next four weeks

## Where I'll use the method

| Week | Work item | Stages I'll run with Copilot and Spec Kit | Why this one |
|---|---|---|---|
| 1 | Add pagination to the account-history endpoint (small ticket) | `/speckit-specify` through `/speckit-implement` | small enough to run the whole loop in a day |
| 2 | The FX-rate refresh change our team owns | spec and plan only; review the plan with the tech lead | the design is where we keep getting surprised |
| 3 | A support-queue bug | `/speckit-specify` for the bug's current and expected behavior, then a failing test first | to see how the method handles a defect |
| 4 | Retrospective with the team | n/a | decide whether to adopt a constitution for our main repo |

## Before I start

- Write `.github/copilot-instructions.md` and a constitution for our service from our ADRs, and have the
  tech lead review both.
- Check which models our organization's Copilot policy enables, whether code review is on for our
  repos, and that Copilot approvals stay off so a person approves every merge.
- Agree with the product owner how they'll record approvals on our tickets.

## How I'll know it's working

- Fewer review rounds per PR (we average three).
- Every PR links its spec and the approval comments.
- I can explain every line of my PRs without opening the chat history.

## Habits I'm keeping

- Manual permissions, one task at a time, a commit per task.
- Break the rule on purpose once per change to check the tests.
- Read the whole diff myself before asking Copilot or a colleague to review.

## Governance check

- **Approvals:** the product owner approves specs and the tech lead approves plans, each in a comment
  on the ticket that cites the commit; I don't approve my own stage.
- **Models and data:** only the models our Copilot policy enables; no customer data or production
  identifiers in prompts, instructions, or the constitution.
- **Review:** a colleague approves every merge; Copilot's review is input, and Copilot approvals stay
  off.
