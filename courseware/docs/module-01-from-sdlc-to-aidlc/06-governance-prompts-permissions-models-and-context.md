# Governance: Prompts, Permissions, Models, and Context

## Introduction

An AI coding assistant sends your organization's code to an external service and, working as an agent, edits files and runs commands on your machine. A regulated firm governs it like any other system that does those things, and the questions are concrete: what may go into a prompt, under which account and terms, what the agent may do without a person, which models are approved and what they cost, and who can see the context you share.

[Demo 01](../../demos/01-orient-the-assistant/) checks these settings in both tools before the first prompt. In [Activity 01](../../activities/01-orient-the-assistant/) you check yours before the first prompt and record the answers in the **Governance check** section at the end of `notes/01-orientation.md`.

---

## What May Go into a Prompt

A prompt includes more than what you type: everything in the context window leaves your machine for the model service, including instruction files, the files the agent read, search results, terminal output it saw, and tool results. The rules therefore cover what the tools gather as well as what you paste.

| Zone | Examples |
|---|---|
| **Fine**, with an approved tool | code and docs in this repository, the synthetic seed data, the change request, your notes, error output from the lab apps |
| **Check your policy first** | code from other teams' private repositories, internal architecture or security documents, support tickets, logs from shared environments |
| **Never** | customer data (names, account numbers, IBANs, card numbers, balances), credentials (passwords, API keys, tokens, connection strings, `.env` files), production identifiers, production data and dumps |

Your organization's policy defines the zones; the table is a typical starting point.

Use **synthetic data only**. The Payments service states the rule where the data lives, in `src/payments/seed.py`:

```python
"""Synthetic seed data for local runs and tests.

Every name and identifier here is invented. No real customer, account number, or bank identifier
may appear in this repository, in tests, or in prompts.
"""
```

Synthetic values also need to fail real-world checks, because a corporate data-loss-prevention (DLP) tool can block a file that holds a number passing a card-number (Luhn) or IBAN checksum, even in a test fixture, so invent values that fail those checks.

Because agents gather context on their own, keep secrets out of the workspace, and refuse any command whose output would print them, such as an environment dump or the contents of a `.env` file. A secret that reaches a prompt has left your control: treat it as exposed, rotate it, and report it the way your policy says. The pull request template in both lab apps carries the same rule as a checkbox: no secrets, customer data, or production identifiers in code, tests, logs, or prompts.

---

## Which Account and Plan You're Signed In With

Data-use terms attach to the account and plan you sign in with, so the same tool can run under your organization's agreement or under personal terms.

### Kiro

- Kiro accepts several sign-ins: GitHub, Google, AWS Builder ID, IAM Identity Center, and external identity providers such as Okta or Entra ID.
- Enterprise accounts are opted out of content use for service improvement. On Free and individual plans, content may be used unless the user clears **Content Collection for Service Improvement** under **Settings**, **Telemetry and Content**. Kiro may still keep Free-tier inputs for up to 60 days to detect abuse, whatever that setting says.
- Sign in through your organization's identity provider, then check the setting anyway and record what it says.
- **Memory** lets Kiro keep what it learns in one session and use it in later ones. It's a per-user setting whose default is **Don't use**; check it, keep it there for the labs, and record it, because memories become part of the context of later sessions. **Memory sync** across your devices (since IDE 1.6.2) needs its own consent and is off by default; leave it off.

### Copilot

- The Accounts menu in VS Code shows which GitHub account Copilot is using. The account that holds your organization's Copilot seat brings the organization's policies: which models, features, and agents are enabled, and any content exclusions.
- A personal GitHub account with its own Copilot plan brings none of those controls and its own data terms. If you have both, check which one VS Code is using before you open a work repository.
- **Content exclusion** (Business and Enterprise plans only) lets administrators list paths Copilot shouldn't use as context. It isn't a security boundary, so it doesn't replace keeping secrets out of the workspace.
- **Copilot Memory** stores user preferences and facts about a repository, and recalls them when a later session starts. On Business and Enterprise seats, user preferences stay off until an organization or enterprise owner enables the policy, but repository memory is allowed unless enterprise, organization, or repository settings restrict it. Your personal setting, under **Copilot settings > Features > Copilot Memory** on GitHub.com, offers user memories, repository memories, both, or **Don't use memories**. VS Code's own memory settings differ between versions and harnesses, and VS Code's and GitHub's docs disagree on their defaults, so search VS Code's Settings for `copilot memory` too. For the labs, choose **Don't use memories**, turn off each memory setting VS Code shows, and record both, because stored memories become part of the context of later sessions without appearing in your prompts. One of those settings, `chat.copilot.memory.local.enabled` (experimental, off by default), writes repository memories to `.github/copilot-memories.jsonl` in the working tree instead.

---

## What an Agent May Do Without Approval

The permission settings from [Chapter 04](04-modes-of-working-and-choosing-a-model.md) are the controls; governance decides how they're set and where.

- **File edits** are visible and reversible. Kiro's Supervised mode and Copilot's Manual level put each change in front of you, and Kiro's checkpoints and Git can undo them.
- **Commands** carry more risk. They run with your account's access, can reach the network or change state outside the repository, and Kiro's checkpoints don't track shell or MCP changes. Copilot at Manual permissions asks before each command that isn't already approved. Kiro applies the rules in `permissions.yaml` (deny beats ask, ask beats allow), kept under `~/.kiro/` outside the repository; in Supervised mode it asks before each action whatever the allow rules say, and a deny rule still blocks. A command that writes or deletes a file, such as PowerShell's `Set-Content` or `Remove-Item`, changes it without the review a file edit gets and outside Kiro's checkpoints, so deny it (in Copilot, **Skip**) and ask the agent to make the change with its file-editing tools.
- **A permission mode isn't a sandbox.** It decides when you're asked, and once you approve a command, it runs with your access. Both tools can also run commands in a sandbox that limits what they can reach on the file system and the network: Kiro's command sandbox, and VS Code's **Sandboxing for terminal** (experimental on Windows). Both are off unless you or your organization turn them on, and an organization can require them.

In the labs the settings stay at Supervised and Manual, and you read each command before you approve it. Your organization decides which modes are allowed in which environments (for example, autonomous modes only in a disposable environment with no credentials) and which commands are always denied.

---

## Approved Models and Cost

- **Kiro:** administrators can turn on an approved-model list, set a default model, and control MCP. With the list on, only the selected models are available, Auto among them only if it's selected, so an organization that wants processing to stay on named models approves only those and leaves Auto off the list.
- **Copilot:** organization policies decide which models are enabled. **Auto** picks one enabled model per request, and **Copilot Fusion** can use several enabled models in one task and bills each one it uses.
- An approval decision covers more than capability and price: where a model is hosted and how its provider handles prompts can differ from model to model, so the approved list belongs to your organization.
- **Cost** is a governance item too. Copilot bills AI Credits (1 credit = $0.01), with 1,900 credits per user per month on a Business seat and 3,900 on Enterprise, pooled across the organization. Kiro bills credits with a multiplier per model. Your organization may set budgets; record what each activity used.

Record the model, or Auto, in your notes and in the pull request template's AI-assistance section, so a reviewer can see what produced the change.

---

## What Context May Be Shared

- **Instruction files are committed.** Kiro steering, `.github/copilot-instructions.md`, `AGENTS.md`, and the Spec Kit constitution are readable by everyone with access to the repository, stay in its history, and are sent with every session. Keep secrets, internal hostnames, and customer details out of them, and review changes to them like code, because they steer every later session.
- **The rest of the trail is shared too.** In a team's repository, spec artifacts, `notes/`, the change-request issue, approval comments, and the pull request description are visible to everyone with access. Write them for every one of those readers.
- **MCP servers and external tools widen what the agent can reach.** An MCP (Model Context Protocol) server gives the agent tools for a database, a ticket system, or a documentation service, and whatever those tools return enters the context and goes to the model. Kiro reads workspace MCP configuration from `.kiro/settings/mcp.json`, and its administrators can control MCP; in both tools, your organization's policy decides which servers are allowed. No lab in this course uses MCP.
- **Integrations act on repository content.** Kiro's GitHub app, for example, responds to `/kiro` on issues and pull requests, so it's another place your code and context go.

---

## Questions to Answer with Your Organization

Vendors' terms change, and the answers that count are the ones in your organization's agreements. Take these to your security, risk, or platform team:

- Where are the models we're approved to use hosted, and in which regions?
- What does each provider retain (prompts, outputs, logs), for how long, and under which agreement?
- Is our content used to train or improve models on our plan, and where is that written down?
- Which models are approved, and is Auto on that list?
- Which permission modes are allowed, and in which environments?
- Which MCP servers, extensions, and integrations are allowed?
- What's our budget, and who can see usage?
- What do I do if a secret or customer data reaches a prompt?

---

## The Governance Check

Every activity's notes end with a **Governance check** section. Activity 01's has five lines:

```markdown
## Governance check

- **Signed in with:** <account and plan or seat; the memory setting; for Kiro, the content-use setting>
- **Model:** <model or Auto, and whether it's on your organization's approved list>
- **What went into prompts:** <repository code and docs only, or anything else>
- **What the agent could do without approval:** <the mode, and what it asked before doing>
- **Cost:** <credits used, from the tool's usage view>
```

Before you fill it in, confirm:

- [ ] **Signed in with:** Kiro through your organization's identity provider, or VS Code with the GitHub account that holds your organization's Copilot seat; memory off and noted (Kiro **Memory** at **Don't use**, or Copilot Memory off); for Kiro, the Telemetry and Content setting noted.
- [ ] **Model:** the model, or Auto, is on your organization's approved list.
- [ ] **What went into prompts:** only repository code, docs, the change request, and synthetic data; no customer data, credentials, or production identifiers.
- [ ] **What the agent could do without approval:** Supervised or Manual all session, with every command approved by you.
- [ ] **Cost:** credits read from Kiro's usage panel or from **Copilot settings > Usage** on GitHub.com.

---

## Summary

- Everything in the context window leaves your machine, so prompts hold only repository code, docs, and synthetic data: never customer data, credentials, or production identifiers.
- Data terms follow the account: sign in through your organization (Kiro's identity provider, Copilot's organization seat), check Kiro's Telemetry and Content setting, and keep Kiro's Memory and Copilot Memory off; Copilot content exclusion isn't a security boundary.
- Permission modes decide which actions wait for you; commands carry the most risk, and Kiro's Supervised mode and Copilot's Manual level put each one in front of you, while a deny rule in Kiro's `permissions.yaml` still blocks.
- Your organization approves the models and the budget; in Kiro, an organization that wants processing on named models approves only those and leaves Auto off the list.
- Instruction files and the rest of the trail are committed and shared, and MCP servers and integrations widen what the agent can reach.
- Record sign-in, model, prompt contents, permissions, and cost in the **Governance check** at the end of every activity's notes.
