# Demos

The instructor's four demos run each stage of the method on the **Cards** service, taking change request ([CR](#glossary))
**CR-311: Freeze and unfreeze a card** from context to a pull request description. Every demo runs in
**both tools at once**: the demo's `kiro/live` folder in Kiro and its `copilot/live` folder in Visual Studio Code ([VS Code](#glossary))
with GitHub Copilot and Spec Kit. While one tool generates, the trail moves to the other. The
[course outline](../outline/md/AIDLC_Workshop_Outline.md) lists the modules they belong to.

## How each demo is organized

```
NN-slug/
├── README.md           # concept, the interleaved demo trail, comparison, fallbacks
├── kiro/
│   ├── start/          # the Cards service where the demo begins
│   ├── live/           # a copy of start/: open it in Kiro and run the demo here
│   └── completed/      # the Cards service where the demo ends
├── copilot/
│   ├── start/          # the same, for VS Code with Copilot and Spec Kit
│   ├── live/
│   └── completed/
└── assets/             # (some demos) files shown in full in README.md
```

Each demo's `start/` is the previous demo's `completed/`; Demo 01 starts from the Cards service as it
ships, with Spec Kit initialized in the Copilot folder. The demos run from the class zip, with
no git: the trails run only the tests, and everything else happens in the tools.

## When a demo goes sideways

- Each demo's README lists fallbacks per tool under *If Kiro does something different* and *If Copilot
  does something different*.
- For any file a tool got wrong, open the same file in `completed/` and paste its content into
  `live/`.
- To reset a `live/` folder, replace it with a fresh copy from the zip (see the
  Teaching Guide's *Before class*).

## The demos

| # | Demo | Module | Starts from |
|---|---|---|---|
| 01 | [Orient the Assistant](01-orient-the-assistant/) | 1 | the Cards service as it ships |
| 02 | [Requirements and Design](02-requirements-and-design/) | 2 | Demo 01's `completed/` |
| 03 | [Tasks and Implementation](03-tasks-and-implementation/) | 3 | Demo 02's `completed/` |
| 04 | [Own the Pull Request](04-own-the-pull-request/) | 4 | Demo 03's `completed/` |

## Related

- [Activities](../activities/): the same stages on the Payments service, for students
- [Documentation](../docs/): the concepts behind each demo
- [Slides](../slides/): one deck per module, each ending with its demo

## Glossary

- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-311 on the Cards service.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course.
