---
title: AI-Driven Development Lifecycle (AIDLC)
subtitle: "Pre-Read: Responsible AI Use"
---

# Pre-Read: Responsible AI Use

**AI-Driven Development Lifecycle (AIDLC) · about 30 minutes · optional**

The workshop's modules assume the ideas in this pre-read: each teaches one stage of the method (requirements, design, tasks, implementation, and the pull request) together with the governance for that stage. Examples name Kiro and GitHub Copilot, the two tools used in the workshop; the practices apply to any assistant. Where this document and your organization's AI-use policy differ, follow the policy.

---

## What a Coding Assistant Is, and What It Isn't

A coding assistant is built on a large language model (LLM), which generates its answer one token (a short piece of text, often part of a word) at a time by predicting a likely continuation from patterns in its training data and from the context sent with the request. The context is everything the tool assembles for the request, from your prompt to the files and command output it read on its own. The model doesn't check its answer against your codebase, the current version of a library, or your business rules. It knows those only if they were in its training data, which stops at a cutoff date, or in the context.

An **assistant** suggests: it completes code as you type, answers questions, and proposes changes you accept or discard. An **agent** acts: it reads and edits files, runs terminal commands, and calls tools and external services, then reads the results and continues until it judges the task done. Kiro and Copilot both work either way, depending on the mode you choose (in Copilot, for example, Ask answers questions and Agent edits files and runs commands). The distinction matters for risk, because an assistant's mistake reaches your code only if you accept it, while an agent's can be written to disk, executed, or sent to a service before you've read it.

Assistants do well where the work follows an existing pattern and a mistake would be easy to see: drafting code in the style the codebase already uses, explaining unfamiliar code, boilerplate and mechanical transformations, tests for precisely specified behavior, searching and summarizing a codebase, and first drafts of docstrings, commit messages, and pull request descriptions. Their characteristic failures look as confident and as well formatted as their correct answers:

| Failure | What it looks like | How you catch it |
|---|---|---|
| Confident invention (hallucination) | A function, setting, or package that doesn't exist; a false statement about your codebase; a report that tests passed when they weren't run | Run the code and tests yourself; check claims against the code or official documentation |
| Inconsistency between runs (non-determinism) | The same prompt produces different code, a different design, or a different answer | Judge each output on its own; keep the approved version in Git |
| Missing context | The answer ignores a rule recorded in a file the tool never read, and fills the gap with a plausible guess | Give the tool the context the task needs; ask which files it read |
| Plausible but wrong code | Code that compiles and passes a happy-path test, but mishandles a boundary, rounding, a time zone, or concurrent requests | Write edge-case tests; review the code against the specification |

Module 1 covers these failure modes and how to verify an assistant's claims.

---

## You Stay Accountable

The author of a change owns every line in it, however it was produced (typed, pasted, accepted from a completion, or written by an agent), and every command they approved an agent to run. Your organization's standards for correctness, security, and review apply to AI-assisted code unchanged. In practice, owning a change means reading every changed line before you commit it, including tests and configuration; being able to explain each change and why it's there; running the tests and checks yourself instead of relying on the agent's summary; and keeping changes small enough to review properly.

Reviews and approvals are human decisions: in the method the workshop teaches, a person approves the requirements, the design, the task list, and the pull request, and each approval is recorded. An assistant can draft and review those artifacts, and its output is input to a person's decision. Your organization's separation of duties still applies: the person who approves an artifact shouldn't be the person who produced it, and the tool that produced it shouldn't approve it, even where a platform setting would let its approval count. At work, a product owner typically approves requirements and an architect or technical lead approves a design; in the labs you play each role yourself.

A model's statement that code is correct, secure, tested, or compliant is a claim to check like any other. Evidence is something a reviewer can inspect: a test that fails without the change and passes with it, a line of code, the output of a check. Models also tend to agree with the framing of a question, so "Is this correct?" invites a yes. Ask instead for the file and line that support an answer, then read them.

---

## What May Go into a Prompt

Every request sends its context to the provider's service under the terms of the account you're signed in with, so treat each prompt as a transfer of data out of your organization, governed by its data-protection and data-classification policies. Never put any of the following into a prompt, into a file the tool can read, or into a test fixture:

- **Customer and personal data:** names, contact details, account and card numbers, balances, transaction histories, or anything else that identifies a real person or account.
- **Credentials and secrets:** passwords, API keys, tokens, private keys, connection strings with credentials, and `.env` files.
- **Production identifiers:** real hostnames, internal addresses, database names, and production account or customer IDs.
- **Confidential documents:** anything your organization classifies as confidential or restricted, such as unreleased financial information, contracts, and security findings.

Code in the approved repository you're working on, public documentation, synthetic data, and your own specs and notes are typically fine. Check your policy before sharing other teams' private code, internal architecture or security documents, support tickets, or logs from shared environments.

Use synthetic data for tests, examples, and prompts: values with the shape of real data, no connection to any real person or account, and obviously fake to anyone who reads them.

```text
customer: Synthetic Customer 01
account:  ACC-1001
tier:     standard
balance:  1250.00
```

Don't invent realistic card numbers or IBANs: one may belong to someone, and data-loss-prevention tools may block files that contain one. A production extract with the names removed isn't synthetic data, because the remaining fields can often identify the customer.

Context the tool reads on its own is part of the prompt: open editor tabs; any workspace file the agent searches or reads, whether Git tracks it or not; instruction files the tool includes automatically (Kiro steering files, `.github/copilot-instructions.md`, `AGENTS.md`); terminal output the agent reads, so a command that prints environment variables sends their values; results from tools and MCP servers (MCP, the Model Context Protocol, is a standard way to connect an assistant to external tools and data); and anything you paste. Keep secrets and real data out of any workspace an agent works in. Copilot Business and Enterprise let administrators exclude content from Copilot's context, but content exclusion isn't a security boundary.

Apply data minimization: send the least data the task needs. Replace real values in a log or ticket before you paste it, and ask aggregate questions instead of questions about individual records. To analyze data you can't share, have the assistant write the query or script, review it, and run it yourself in an environment approved for that data.

If something sensitive reaches a prompt, deleting the conversation doesn't recall it. Have an exposed credential rotated, and report the exposure as your policy requires.

---

## Use Approved Tools, Accounts, and Models

The same editor can run under different accounts, and the account decides the terms. An organization account (a Copilot Business or Enterprise seat, or a Kiro account signed in through your organization's identity provider) carries your organization's agreement with the vendor: data-handling and retention terms, administrator policies, approved models, and logging. A personal account carries the vendor's terms for individuals, and some individual plans allow the vendor to use your content to improve its service unless you opt out. Kiro, for example, opts Enterprise accounts out of content use for service improvement, while Free and individual plans may have content used unless the user opts out. If you also use a tool on personal projects, check which account is signed in before you open work code.

Unapproved tools (a browser chatbot, an editor extension, an MCP server nobody has vetted) sit outside your organization's controls. Organizations approve tools through third-party-risk and data-protection reviews; request any tool you need through that process.

Models differ in capability and in how their providers handle data, and your organization may approve only some of them; Kiro administrators, for example, can enforce an approved-model list and a default model. Both tools offer **Auto**, which routes each request to a model the tool chooses. Confirm that your policy allows Auto before you use it: an organization that must keep processing on named models approves only those, and in Kiro leaves Auto off the approved list. Module 1 covers choosing a model for a task.

Cost is a governance concern too: both tools meter usage in credits (Kiro credits, and AI Credits in Copilot), and models consume them at different rates. An agent session that reads many files and iterates on its own output uses more than a chat question, and using the most capable model for every request spends a shared budget, which your organization sets and tracks, on work a smaller model would do as well.

---

## What an Agent May Do Without Approval

The permission setting decides which of an agent's actions wait for you. In the most supervised setting you see each command before it runs and keep or reject each file change; more autonomous settings let actions proceed without asking.

| | Kiro | GitHub Copilot in VS Code |
|---|---|---|
| Supervised setting (used all day in the workshop) | **Supervised** (where the chat shows an Autopilot switch instead: off) | **Manual permissions** (the default) |
| More autonomous settings | **Accept file changes**; **Approve for me**, where a model approves the actions no rule settles | **Assisted permissions**, **Allow all**, and the separate **Autopilot** mode |

Read the whole command before you approve it, and refuse any you don't understand; you can tell the agent what to do instead. Take particular care with commands that delete files, push or rewrite Git history, install packages, change configuration, print environment variables, or reach the network. If your tool lets you allow a command permanently, keep that list short and limited to read-only or project-scoped commands, such as running the tests. In Kiro, command rules live in a permissions file where deny beats ask and ask beats allow.

Review every edit in the diff instead of the agent's summary, which can omit a file or describe a change it didn't make. Commit at each reviewed point so Git holds a known state to return to. Kiro's checkpoints restore the agent's file changes but don't track shell commands or MCP calls, so they can't undo what a command did.

Apply least privilege: give an agent only the tools and access the task needs. Connect only the MCP servers the task uses, with tokens scoped as narrowly as works (read-only where possible, one project instead of all). Never put production credentials, or credentials with write access to shared systems, in the environment an agent runs in.

Each approval prompt is a point where a person can catch a wrong command or an edit outside the task, and autonomous settings remove those points. An agent following a misunderstood prompt, or an instruction injected into something it read (next section), can make many changes before anyone looks, and some of their effects can't be undone. With Approve for me, the approver is a model, so the record shows an approval that no accountable person made. A regulated environment expects someone to account for every change to its systems, so keep the supervised setting for work code unless your policy allows more in a specific, isolated environment, such as a disposable one with no credentials and no real data. For the same reason, the workshop runs one task at a time, with a review after each.

---

## Untrusted Content and Prompt Injection

A model processes all the text in its context the same way and can't reliably tell your instructions from instructions inside the data it reads. **Prompt injection** is text in that data, placed deliberately or not, that the model follows as an instruction. For an agent, following it can mean running a command, editing a file outside the task, weakening a test, adding a dependency, or sending data somewhere. Injected text can appear in any content you didn't write: comments and documentation in source files and dependencies; issues, pull request descriptions, and comments; web pages the agent fetches; output from tools and MCP servers, such as an API response or a database row; and instruction files. It can also be hidden from a human reader in HTML comments, collapsed sections, or characters that don't render.

The highest risk comes from a session that combines three things: access to private data (code, credentials in the environment, records a tool returns), exposure to untrusted content, and a way to send data out (a web request, a comment posted to an issue, a push, or a link or image address with data embedded in it). With all three present, an injected instruction can direct the agent to read the private data and send it out, and removing any one of the three closes that path.

Habits that limit the risk:

- Treat everything an agent reads that you didn't write as untrusted, including the issue you handed it.
- When a task needs untrusted input, such as summarizing an external issue or reading a web page, keep secrets and real data out of reach and disconnect network-capable tools.
- Check each proposed command for network access (`curl`, `Invoke-WebRequest`, a package install from an unfamiliar source) and each edit for scope.
- Stop when the agent's plan changes direction for a reason your prompt doesn't explain, and look at what it read immediately before.
- Review changes to instruction files and MCP configuration as carefully as code, because they steer every later session.
- Report suspected injection through your security process.

Module 4 returns to prompt injection with a worked example.

---

## Generated Code: Licenses, Dependencies, and Security

Assistants add dependencies readily, and a suggested package may be outdated, unmaintained, vulnerable, or nonexistent. A package name a model invents can later be registered by someone else, so installing an unchecked name can install whatever they published. Every new direct dependency needs approval under your organization's process, which typically checks the license, maintenance, known vulnerabilities, and source. Look for new dependencies in every diff, including project and lock files. In the workshop's lab apps, CI fails on any dependency that isn't on the approved list.

Licenses carry obligations: copyleft licenses, for example, can require you to publish your own source code under the same license when you distribute the software, and your organization likely keeps a list of approved licenses. Models can also reproduce close copies of public code they learned from, most often well-known algorithms or long, distinctive passages. If a generated block looks like it came from a known project, find the source and its license, or ask for a different implementation. The legal position of AI-generated code is still being settled, so follow your organization's legal or open-source guidance.

Generated code carries the common weaknesses of the public code it learned from, and an assistant rarely flags them on its own. Look in particular for queries or commands built by concatenating input, missing authorization checks, credentials written in as default values, sensitive values in logs or error messages, certificate verification turned off to get past an error, and homemade cryptography. Ask the assistant to review a change for specific weaknesses and to cite the line for each finding, then check each one yourself. Your organization's scanners and the pull request's automated checks add coverage; none of them replaces your review.

When you review generated tests, watch for expected values copied from what the code currently returns, so the test confirms whatever the code does, bugs included; assertions that check only that no exception was raised, or only a status code; mocks that replace the logic under test; happy-path cases alone; and a failing test "fixed" by weakening its assertion. A useful test fails when the behavior it names is broken. For new behavior, watch the test fail before the change and pass after it, and read any change to an existing test as carefully as a change to production code.

---

## Transparency and Records

Disclose AI assistance in every pull request: the tool, the model (or Auto), what the assistant generated (requirements, design, tasks, code, tests, the description itself), and a statement that you've read every changed line. Disclosure tells reviewers where to look harder and records how the change was produced. The lab apps' pull request template has these fields; your team may also use a commit trailer (a `Key: value` line at the end of a commit message).

Record each approval with who approved, what they approved, and which version, such as a commit SHA. An artifact edited after approval is no longer the approved artifact, and an approval that doesn't name a version can't be tied to what shipped. In a team, the approver comments on the change-request issue, citing the approved artifact's commit; the workshop's labs have no issue or commits, so you record each approval as a line in the activity's notes.

Keep traceability from the change request to the merged pull request: the requirements link to the change request, the design to the requirements, each task to the requirements it implements, and the pull request to the change request and the approved specification. Keep these artifacts in the repository under version control. Chat history doesn't serve as the record, because it may not be retained and reviewers can't see it.

A firm in a regulated industry is expected to show that changes to its systems were authorized, reviewed, and tested, and to explain them to internal audit, risk and compliance functions, and regulators, sometimes long after the people involved have moved on. AI assistance adds questions to that record: which tool and model produced the change, what data it was given, and who checked its output. Your organization's model-risk, third-party-risk, data-protection, and change-management policies define what must be recorded and for how long. In the workshop's method, the normal work products (specs in the repository, approval comments, the pull request and its review) form that record.

---

## Before the Workshop

Do these three things before the day:

1. **Confirm your account and its terms.** Check which account your tool is signed in with, and that it's your organization's license: a Copilot Business or Enterprise seat, or Kiro through your organization's sign-in. Read, or ask about, the data terms that apply to it. If you also use a personal plan, check its content-use setting; in the Kiro IDE it's the **Content Collection for Service Improvement** checkbox, under Settings → User → Application → Telemetry and Content.
2. **Find your policies.** Locate your organization's AI-use policy and approved-model list, and note what they say about Auto model selection, MCP servers, permission modes, and disclosure in pull requests.
3. **Bring one work item.** Pick one real, non-sensitive item from your backlog where you might apply the method, such as a small feature or bug fix in an existing codebase. Describe it without customer data, credentials, or confidential details.

---

## Questions to Bring

1. Which account and plan does your assistant run under today, and what do its terms say about how your prompts and code are used?
2. In a recent session, what did your assistant read that you didn't choose to send (open files, terminal output, tool results), and would any of it fall on the "never" list?
3. Which actions do you let an agent take without asking, and which of their effects could you not undo?
4. The last time you accepted generated code, what evidence did you have that it was correct, beyond the assistant's own account?
5. If an auditor asked about a change you merged last month, could you show who approved its requirements and design, which version they approved, and what the AI generated?
6. Where in your team's process would an approval between stages reduce the most risk, and where would it add delay without reducing any?
