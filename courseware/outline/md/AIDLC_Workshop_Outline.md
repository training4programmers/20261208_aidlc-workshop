---
title: AI-Driven Development Lifecycle (AIDLC)
subtitle: Course Outline
---

# AI-Driven Development Lifecycle (AIDLC)

**Course Outline**

---

## Course Description

This applied workshop gives software engineers a disciplined, spec-driven way of working with AI coding
assistants in existing codebases. Across four connected labs, participants take a single change request
through requirements, design, tasks, and implementation to a reviewed pull request, with a human
approval at each stage. The governance considerations that apply to each step are covered as the step
is taught, so responsible use suited to a regulated financial-services environment is built in
throughout.

**Scope:** The workshop teaches a method and the concepts behind it, not a tour of tool features.
Participants practice in the assistant they already use. It applies AI within the organization's
existing delivery lifecycle and does not require building or training machine-learning models. The full
3-day course remains available for teams that want role-based labs across every SDLC phase.

- **Duration:** 1 day
- **Platform (this edition):** Labs run locally on participants' own machines from the class files, in
  Kiro or in VS Code with GitHub Copilot and GitHub Spec Kit. The lab codebases are FastAPI services in Python 3.11 or later. In Lab 4, participants review a teammate's
  pull request in the editor and draft the pull request description instead of opening a pull
  request; a bonus Lab 5 opens a real pull request in the participant's own GitHub account. The instructor demonstrates every stage in both tools.

---

## Course at a Glance

| | |
|---|---|
| **Audience** | Software engineers who have GitHub Copilot or Kiro, including those who use them only occasionally |
| **Tools** | GitHub Copilot with spec-kit, and Kiro. Participants work in the tool they use day to day. |
| **Hands-on work** | Four connected labs, one per module, each with a Copilot track and a Kiro track |

---

## Prerequisites

- Professional software development experience and working knowledge of the SDLC and Agile practices
- Familiarity with Git and pull requests
- Licensed access to GitHub Copilot or Kiro, provisioned and tested before the session
- Access to the lab repository on GitHub, confirmed before the session
- Optional: a 30-minute pre-read on responsible AI use, provided in advance

---

## Learning Objectives

By the end of the workshop, participants will be able to:

- Explain how AI assistants and agents work, where they fail, and what that means for the developer's
  responsibility
- Give an assistant the context it needs to work in an existing codebase
- Drive a change through requirements, design, tasks, and implementation, with a human approval at each
  stage
- Review AI-generated code and tests critically, and take ownership of the resulting pull request
- Identify the governance considerations that apply at each step of AI-assisted work

---

## Agenda

### Module 1: From SDLC to AIDLC: Assistants, Agents, and Context

- How assistants and agents change the developer's role, and the path from AI-augmented to AI-driven
  delivery
- Failure modes: hallucination, non-determinism, context limits
- Modes of working, including auto mode, and choosing a model for the task
- Orienting an assistant in an existing codebase: repository context and instruction files
- Governance considerations: what may go into a prompt, what an agent may do without approval, approved
  models and cost, and what context may be shared

**Lab 1:** Orient the assistant in the lab codebase, ask it to explain how the application works, and
verify its answers against the code.

### Module 2: Spec-Driven Development: Requirements and Design

- Exploratory prompting versus specification-driven work, and when each is appropriate
- The four stages: requirements, design, tasks, and implementation, with an approval gate between each
- How Kiro and spec-kit implement the same method
- Demonstration: requirements and design for a change to an existing service, shown in both tools
- Governance considerations: human approval, traceability, and conformance with existing architecture
  and standards

**Lab 2:** Write and approve the requirements and design for a small change to the lab application.

### Module 3: Implementation and Testing from a Spec

- Breaking a design into small, reviewable tasks
- Implementing one task at a time and reviewing each change
- Generating tests and judging whether they are meaningful, using synthetic data only
- Demonstration: tasks and implementation, shown in both tools
- Governance considerations: no blind acceptance of generated code, small changes, and awareness of new
  dependencies and their licenses

**Lab 3:** Break the Lab 2 design into tasks and implement them with tests.

### Module 4: Owning the Pull Request

- The developer's accountability for AI-assisted code, and reviewing your own changes before others do
- AI-assisted review and its limits
- Automated checks on the pull request with GitHub Actions
- Making the method routine in day-to-day work
- Governance considerations: mandatory code review, and agentic risks such as prompt injection and
  excessive permissions

**Lab 4:** Review your own changes, open a pull request that you can explain line by line, and write a
personal plan for where you will apply the method in your own work over the next few weeks.
