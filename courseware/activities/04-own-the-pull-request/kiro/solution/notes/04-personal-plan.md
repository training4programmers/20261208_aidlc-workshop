# Activity 04: My plan for the next four weeks

## Where I'll use the method

| Week | Work item | Stages I'll run with Kiro | Why this one |
|---|---|---|---|
| 1 | Add a reason code to the statement-export failure log (small ticket) | requirements, tasks, implement | small enough to run the whole loop in a day |
| 2 | The settlement cut-off change our team owns | requirements and design only; review the design with the tech lead | the design review is where we keep getting surprised |
| 3 | A bug from the support queue | Kiro's bugfix spec: current, expected, and unchanged behavior | to try the bug workflow on a real defect |
| 4 | Retrospective with the team | n/a | decide whether to keep steering files in our main repo |

## Before I start

- Write steering for our service from the ADRs and the onboarding doc, and have the tech lead review it.
- Ask our Kiro admin which models are approved and whether Auto is on the approved list.
- Agree with the product owner how they'll record approvals on our tickets.

## How I'll know it's working

- Fewer review rounds per PR (we average three).
- Every PR links its spec and the approval comments.
- I can explain every line of my PRs without opening the chat history.

## Habits I'm keeping

- Supervised mode, one task at a time, a commit per task.
- Break the rule on purpose once per change to check the tests.
- Read the whole diff myself before asking for an AI or human review.

## Governance check

- **Approvals:** the product owner approves requirements and the tech lead approves designs, each in a
  comment on the ticket that cites the commit; I don't approve my own stage.
- **Models and data:** only the models our Kiro admin approves; no customer data or production
  identifiers in prompts or steering.
- **Review:** a colleague approves every merge; AI review findings are input to that review.
