# Welcome to AI-Driven Development Lifecycle (AIDLC)

![Judge Logo](images/judge-logo.png "Judge Logo")

As a leading provider of corporate learning services for companies of all sizes and industries, Judge employs a strategic approach to learning that meets organizational training goals while strengthening business outcomes. Regardless of when, where, or how you want to train your team, our solutions are engineered to engage and support employees throughout their learning journey.

*A one-day applied workshop · Kiro, or GitHub Copilot with GitHub Spec Kit*

This workshop gives software engineers a disciplined, spec-driven way of working with AI coding
assistants in existing codebases. In four connected labs you take one change request through
requirements, design, tasks, and implementation to a reviewed pull request, with a human approval at
each stage, and with the governance that applies to each step built in. You work in the tool you use
day to day: **Kiro**, or **VS Code with GitHub Copilot and GitHub Spec Kit**. The instructor demonstrates
every stage in both.

## Schedule

### Class Times

- 9am to 5pm CT

### Breaks

- Morning #1: 10:05am to 10:15am CT
- Morning #2: 11:20am to 11:30am CT
- Lunch: 12:30pm to 1:30pm CT
- Afternoon #1: 2:35pm to 2:45pm CT
- Afternoon #2: 3:50pm to 4:00pm CT

## Outline Summary

### Welcome and setup

- The method, the two tracks, and the two lab apps
- Setup, guided by the instructor

### Module 1: From SDLC to AIDLC: Assistants, Agents, and Context

- How assistants and agents change the developer's role; from AI-augmented to AI-driven delivery
- Failure modes: hallucination, non-determinism, context limits
- Modes of working, including auto mode, and choosing a model
- Orienting an assistant in an existing codebase: repository context and instruction files
- Governance: what may go into a prompt, what an agent may do without approval, approved models and
  cost, and what context may be shared
- Lab 1: orient the assistant, ask how the application works, and verify the answers against the code

### Module 2: Spec-Driven Development: Requirements and Design

- Exploratory prompting versus specification-driven work
- The four stages, with an approval gate between each; how Kiro and Spec Kit implement them
- Governance: human approval, traceability, and conformance with existing architecture and standards
- Lab 2: write and approve the requirements and design for a change

### Module 3: Implementation and Testing from a Spec

- Small, reviewable tasks, implemented one at a time
- Generating tests and judging whether they're meaningful, with synthetic data only
- Governance: no blind acceptance of generated code, small changes, and new dependencies and their
  licenses
- Lab 3: break the design into tasks and implement them with tests

### Module 4: Owning the Pull Request

- Accountability, self-review, AI-assisted review and its limits, and automated checks
- Governance: mandatory review, prompt injection, and excessive permissions
- Lab 4: review your own change, draft a pull request description you can explain line by line, review a teammate's pull request, and plan where you'll use the method next
- Bonus Lab 5: open a real pull request in your own GitHub account

## Courseware

NOTE: The class is taught through live demos and hands-on activities on your own machine. The documents below are for reference.

- [Course Outline](./courseware/outline/pdf/AIDLC_Workshop_Outline.pdf)
- [Documentation](./courseware/docs/)
- [Slides](./courseware/slides/)
- [Demos](./courseware/demos/)
- [Activities](./courseware/activities/)

## License

The programming code authored by the instructor in this repository is made available under the [MIT license](LICENSE). However, please note that the course documents, exercise instructions, and course outline are provided exclusively for students enrolled in this course and are not to be shared, transferred, or sold to others.

<br><br>
Course content and teaching is provided by:<br>

[![Cloud Contraptions Logo](images/cloud-contraptions-logo-dark.svg "Cloud Contraptions Logo")](https://www.cloudcontraptions.com/)
