# Activities

Four connected activities take one change request ([CR](#glossary)), **CR-2048: Daily outbound transfer limit**, through
the method on the Payments service: orient the assistant, write and approve the requirements and
design, implement the tasks with tests, and own the pull request. Each activity has a **Kiro** track
and a **GitHub Copilot + Spec Kit** track; do the one for the tool you use day to day. The
[course outline](../outline/md/AIDLC_Workshop_Outline.md) lists the modules they belong to. A bonus
fifth activity opens a real pull request on GitHub, during class if you finish early or after it.

## How each activity is organized

```
NN-slug/
├── README.md           # objective, prerequisites, shared inputs (change request, checklists), requirements
├── README-kiro.md      # the complete steps for the Kiro track
├── README-copilot.md   # the complete steps for the Copilot + Spec Kit track
├── kiro/
│   ├── begin/          # the Payments service where this activity starts
│   ├── end/            # a copy of begin/: you work here
│   └── solution/       # one good answer: the service at the end of this activity
├── copilot/            # the same three folders for the Copilot track
└── assets/             # (some activities) files to paste, shown in full in README.md
```

Activity 04's `review/` folder, in each of its stage folders, holds a teammate's pull request to
review. The bonus Activity 05 is one `README.md` for both tools, with no stage folders: it works in
your Activity 04 `end` folder.

Each activity's `begin/` is the previous activity's `solution/`, so every activity starts from the same
place whatever happened in the last one. Activity 01's `begin/` is the Payments service as the team
has it, plus, in `copilot/`, the files `specify init` writes. The application code in both tracks'
folders is the same; the context files, specs, and notes differ by tool.

## Activities and demos

Each activity follows the demo with the same number: the instructor runs the stage on the Cards
service in both tools, then you run it on the Payments service in yours. Kinds:

- **Explore**: understanding a codebase and checking what the assistant says about it
- **Build**: producing an approved artifact or a change
- **Review**: judging and owning a change
- **Bonus**: optional, with no demo and no time in the schedule

## The activities

| # | Activity | Module | Kind | Time |
|---|---|---|---|---|
| 01 | [Orient the Assistant](01-orient-the-assistant/) | 1 | Explore | 32 min |
| 02 | [Requirements and Design](02-requirements-and-design/) | 2 | Build | 35 min |
| 03 | [Tasks and Implementation](03-tasks-and-implementation/) | 3 | Build | 35 min |
| 04 | [Own the Pull Request](04-own-the-pull-request/) | 4 | Review | 32 min |
| 05 | [Open a Real Pull Request](05-open-a-real-pull-request/) | 4 | Bonus | 20 min |

## Working an activity

1. In your tool, open the activity's `<track>\end` folder from the class files in `$HOME\aidlc-class`.
   Open only an `end` folder, never a folder above it: the assistant would read the solutions.
2. Read the activity's `README.md`, then follow your track's README.
3. Compare your result with `<track>/solution/` after you finish, not before.
4. When you're done, **email your instructor**.

Nothing is committed or pushed in Activities 01 to 04: the folders are local, and the next activity
starts from its own `begin/`. Only the bonus Activity 05 runs git, to push your work to your own
repository.

## Related

- [Demos](../demos/): the same stages on the Cards service, in both tools
- [Documentation](../docs/): the concepts behind each activity

## Glossary

- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
