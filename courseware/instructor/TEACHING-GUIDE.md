# Teaching Guide: AI-Driven Development Lifecycle (AIDLC)

The course profile, `AGENTS.course.md` at the root of the course repository, holds the design rules;
this guide is the running order.

---

## How the pieces fit

| Artifact | Role in the room |
|---|---|
| [Slides](../slides/md/) | One deck per module plus a welcome deck; each module deck ends with its demo and activity |
| [Demos](../demos/) | The instructor runs each stage on the Cards service in Kiro and in VS Code with Copilot and Spec Kit, side by side, in each demo's `live` folders |
| [Activities](../activities/) | Students run the same stage on the Payments service, in their own tool, in each activity's `end` folder, with a README per track |
| [Docs](../docs/) | The reference behind each module; the activities name the chapters to read |
| [Setup](../setup/) | The coordinator checklist, and the block 0 setup steps and checker |

---

## The day

| Block | Time (sample) | Content |
|---|---|---|
| 0 | 9:00 to 10:00 | Welcome and setup (deck 00) |
| n/a | *Break 10:00 to 10:10* | |
| 1 | 10:10 to 11:25 | Module 1: From SDLC to AIDLC |
| n/a | *Break 11:25 to 11:35* | |
| 2 | 11:35 to 12:50 | Module 2: Spec-Driven Development: Requirements and Design |
| n/a | *Lunch 12:50 to 1:35* | |
| 3 | 1:35 to 2:50 | Module 3: Implementation and Testing from a Spec |
| n/a | *Break 2:50 to 3:00* | |
| 4 | 3:00 to 4:15 | Module 4: Owning the Pull Request, and the wrap-up |

Shift the clock to the client's hours; keep the block lengths.

**The rhythm of a module block (75 minutes):** about 12 minutes of deck, 20 of demo, 35 of activity, and
8 of debrief. Block 1 runs about 15 minutes of deck and 32 of activity; block 4 runs about 10 of
deck, 18 of demo, and 32 of activity, leaving 15 for the debrief and the wrap-up.

---

## Block map

| Block | Focus | Deck · Demo → Activity |
|---|---|---|
| 0 | Welcome, the method, the two tracks; setup, guided live: read access to the class repo, the class files in `$HOME\aidlc-class`, the setup check (which also tests Activity 01's `end` folder), and that folder open in each student's tool | deck 00 |
| 1 | Assistants and agents, failure modes, modes and models, orienting an assistant, governance of prompts and permissions | deck 01 · demo 01 → **activity 01** |
| 2 | Exploratory vs spec-driven, the four stages and gates, Kiro specs, Spec Kit, reviewing requirements and design, approval and traceability | deck 02 · demo 02 → **activity 02** |
| 3 | Tasks, one task at a time, meaningful tests, dependencies and licenses | deck 03 · demo 03 → **activity 03** |
| 4 | Self-review, the pull request, CI checks, AI review, mandatory review, prompt injection, permissions, making it routine | deck 04 · demo 04 → **activity 04** (also reviews a teammate's pull request) |

Each activity starts from the previous activity's `solution` folder, so a student who doesn't finish
moves on with the class to the next activity's `end` folder. The bonus [Activity 05](../activities/05-open-a-real-pull-request/) has no block: a student who finishes Activity 04 early can start it, and the others do it after class.

---

## Block 0: welcome and setup (60 minutes)

| Minutes | Step |
|---|---|
| 0 to 12 | Deck 00: the day, the method, the two tracks, the apps, the ground rules |
| 12 to 20 | Give any student who can't open the class repo read access (see the [Deployment Guide](DEPLOYMENT-GUIDE.md#on-the-day)); students accept the invitation |
| 20 to 45 | Guide setup ([Setup Instructions](../setup/SETUP-STUDENT-MACHINES.md)): the class files in `$HOME\aidlc-class`, the setup check from `$HOME\aidlc-class\setup` (`py check_setup.py --track kiro`, or `--track copilot`; it checks for Python 3.11 or later, and that Activity 01's `end` folder installs with pip and its tests pass), and that `end` folder open in each student's tool |
| 45 to 60 | Fix failures; tour the class repo in the browser: activities, the track READMEs, the `begin`, `end`, and `solution` folders, docs |

Students who finished setup early read Module 1's
[Failure Modes](../docs/module-01-from-sdlc-to-aidlc/03-failure-modes.md).

---

## Block 4: the pull request and the wrap-up (75 minutes)

| Minutes | Step |
|---|---|
| 0 to 10 | Deck 04 |
| 10 to 28 | Demo 04 |
| 28 to 60 | Activity 04: self-review, the pull request description, a review of the teammate's pull request in `review/`, the plan |
| 60 to 70 | Debrief |
| 70 to 75 | Wrap-up: a few students read one row of their `notes/04-personal-plan.md` |

---

## Running the demos in both tools

Every demo shows both tools on the same stage of CR-311. The trails are interleaved: while one tool
generates, the next step starts or reviews in the other.

- **Screen:** Kiro with the demo's `kiro\live` folder on the left half, VS Code with its
  `copilot\live` folder on the right half, one terminal in each. Increase the editor font size in both.
- **Order:** start Kiro's generation first (it usually takes longer), then Copilot's, then review in
  the order they finish.
- **Settings:** Kiro in **Supervised**, Copilot at **Manual**, the same model choice in both (Auto, or a
  named model the client approves).
- **When one tool is slow or wrong:** keep going in the other tool; for the slow one, open the same
  file in the demo's `completed` folder and paste it into `live` instead of waiting.
- **Compare the two:** each demo README has a *Compare the two* table; show both tools' files side by
  side for it.

---

## Before class

Each demo runs in its own `kiro\live` and `copilot\live` folders, and each activity in its own
`kiro\end` and `copilot\end` folders, taken from the class zip, as the students' are.
Nothing is pre-staged in git.

1. Extract the class zip, `aidlc-class.zip`, to `$HOME\aidlc-class`, so that folder holds `index.html`
   and the course's folders (`activities`, `demos`, and the rest). A deeper path can push the stage
   folders' Python environments past Windows' path-length limit.
2. Set up each of the eight demo `live` folders and the eight activity `end` folders (`kiro` and
   `copilot` in each), and run its tests once. This creates each folder's `.venv` and installs its
   packages; Spec Kit's skills call that `.venv` in the Copilot folders:

   ```powershell
   $classFiles = "$HOME\aidlc-class"
   Get-ChildItem "$classFiles\demos\*\*\live", "$classFiles\activities\*\*\end" | ForEach-Object {
       Push-Location $_
       py -m venv .venv
       .venv\Scripts\python -m pip install -q -r requirements.txt
       .venv\Scripts\python -m pytest -q
       Pop-Location
   }
   ```

   **Expected:** `24 passed` six times (Demos 01 to 03, which start before the CR-311 tests exist),
   `34 passed` twice (Demo 04), `42 passed` six times (Activities 01 to 03, which start before the
   CR-2048 tests exist), then `53 passed` twice (Activity 04).
3. Open each demo `live` folder once in its tool (`kiro\live` in Kiro, `copilot\live` in VS Code) and
   trust it, so the trust prompt doesn't appear during the demo.
4. To reset a demo or an activity after a rehearsal, delete its `live` or `end` folder, extract the
   same folder from the zip again, and set it up and run its tests as in step 2. Rehearse from the
   class zip, not from a clone of the class repo: a clone also holds the course maintainers' files,
   among them a root `AGENTS.md` that describes the answers and `.claude` agents that VS Code lists.

---

## Watch-outs

### Setup risks

- **Accounts.** Students signed in with a personal Kiro login or a personal Copilot account are outside
  the client's policies; check in block 0, not after Activity 01's governance check.
- **Enterprise Managed User accounts** can't be given access to the class repo; use the
  [EMU fallback](DEPLOYMENT-GUIDE.md#emu-fallback).
- **Python.** Each lab folder's `.venv` comes from the Python that `py` starts (normally the newest
  installed), which must be 3.11 or later; the setup check runs with the same one and reports it.
  Without `py`, students run `python -m venv .venv` instead.
- **Proxies and mirrors.** pip reads a package mirror from `PIP_INDEX_URL`. Behind TLS inspection, pip
  24.2 and later also trusts the certificates in the Windows certificate store, where the proxy's root
  certificate usually is. A `.venv` made with Python 3.11 starts with pip 24.0 (checked with 3.11.15),
  which uses only its own certificate bundle: on 3.11, set `PIP_CERT` to the proxy's root certificate
  file, or use Python 3.12 or later.
- **Kiro credits.** Kiro Free's 50 monthly credits are too few for the day; the client must provide a
  paid or organization plan.
- **The wrong folder opened in a tool.** A student who opens `$HOME\aidlc-class`, or any folder above
  an `end` folder, in Kiro or VS Code gives the assistant every solution; have them close it and open
  the activity's `end` folder (or, to follow a demo, that demo's `live` folder).
- **A deep path.** Class files in a folder deeper than `$HOME\aidlc-class` can push a stage folder's
  `.venv` past Windows' path-length limit.

### Product checks before each delivery

Run these a week before and update the course if anything changed (record the date in the profile's
Currency section):

- [ ] Kiro: the mode names (Supervised, Accept file changes, Approve for me, and the Autopilot switch
  the chat shows where Approve for me isn't available), the Memory default (**Don't use**; **Off**
  before 1.4.215), how steering is generated under **Agent Steering & Skills** (**Steering** in older
  builds: Kiro's docs name **Generate Steering Docs** or **+** > **Foundation steering files**; IDE
  1.6.42 showed no Generate button, and its **+** menu item was **Project steering files**), starting
  a spec from **Spec** in the chat pane (Feature or **Build a Feature**, Requirements-First or
  **Requirements**, whether the settings preselect a workflow, and whether **+** under **Specs** still
  opens a one-line box that flattens a multi-line prompt), **Start task** and **Run All Tasks**, the Markdown **Review** button; Kiro
  reviewer (`kiroAgent.codeReview.enabled`) and memory sync stay off; any steering or skills the
  organization distributes, which appear next to the repository's; where the account menu shows the
  sign-in, and how the chat lists the files it reads. Students use the Kiro IDE, not only the Kiro for
  VS Code extension, whose labels differ.
- [ ] Kiro's **Agent Autonomy** setting is **Supervised** on the demo machine before Demo 01, so new
  chats start Supervised; on a fresh install of IDE 1.6.42, new chats started in Autopilot.
- [ ] Spec Kit: in a Copilot `end` or `live` folder, after the two setup commands, the skills
  are `/speckit-<name>` and call the folder's `.venv/Scripts/python.exe`; `SPECIFY_FEATURE_DIRECTORY`
  is still honored by `/speckit-specify`. The Copilot stage folders hold Spec Kit 1.4.0's files; if you
  move to a newer version, regenerate them and update the profile and every file that names the
  version.
- [ ] VS Code: Activity 01's *Possible prompt* for the instructions file writes `.github/copilot-instructions.md`; the **Session
  Target** picker defaults to **Copilot**; the one menu that holds the agent mode (Interactive,
  Plan, Autopilot) and the permission level (Manual permissions, Assisted permissions, Allow all); whether the model picker shows Auto,
  Copilot Fusion, or both; the `/speckit-*` skills load from `.github/skills/` on the client's seats
  (an enterprise that requires skills to come from plugins, through the
  `strictPluginOnlyCustomization` setting, can block them); any plugins the client's team defaults
  enable.
- [ ] Copilot Memory: how the client's policy treats the two scopes (on Business and Enterprise, user
  preferences stay off until an owner enables them, and repository memory is allowed unless a setting
  restricts it), that a student can turn memory off with the personal setting **Don't use memories**
  (**Copilot settings > Features > Copilot Memory** on GitHub.com), and which memory settings VS
  Code's Settings shows for `copilot memory` in the Copilot harness. VS Code's docs list
  `chat.copilot.memory.enabled` (default on) and GitHub's docs call it off by default, but VS Code
  1.149.0 showed only `chat.copilot.memory.local.enabled` (keep it off) and
  `chat.copilot.memory.mode`; students turn off whichever memory settings appear.
- [ ] The bonus Activity 05: with a seat like the client's, open a pull request in a private
  repository in a personal account, and check that CI runs on it and whether Copilot appears in
  **Reviewers**; code review on such a repository depends on the seat and the organization's policy.
- [ ] Run the validations (`courseware/validations`), and rehearse Activities 01 to 04 in their `end`
  folders and the demos in their `live` folders, once in each tool, from the class zip (see
  [Before class](#before-class)). Check that Kiro and the Copilot harness both work in a folder that
  isn't a git repository, that `/speckit-specify` leaves the open question for `/speckit-clarify` when
  the prompt asks it to, and that Demo 03's dependency prompt reaches an approval.

### Known issues

- The bonus Activity 05 pushes to github.com over HTTPS with git, which needs the proxy to allow git
  traffic, and some organizations don't allow course code in personal repositories. A student who
  can't push skips Activity 05; nothing else depends on it.

- Spec Kit's skills run their helper scripts with the open folder's `.venv\Scripts\python.exe`, which
  the folder's two setup commands create. A Copilot-track student whose `/speckit-` command can't find
  Python runs the two setup commands in the open folder, then sends the command again.
- `/speckit-specify` can present the open question itself, as a table of options, before
  `/speckit-clarify` runs; the Activity 02 and Demo 02 steps cover both. `/speckit-clarify` asks for
  answers of five words or fewer and asks again when a reply is longer. It can ask up to five
  questions, one at a time, and a reply of `done` ends it; Activity 02's Expected and Demo 02's *If
  Copilot does something different* cover a second question.
- Kiro (IDE 1.6.42), while generating steering or in a **Start task** sub-agent, can propose a
  PowerShell command that writes a file, such as `Set-Content` or `[IO.File]::WriteAllText`. A file
  written that way skips Supervised review and isn't in a checkpoint. Choose **Deny** and reply asking
  Kiro to make the change with its file-editing tools. The `standards.md` steering file that Demo 01
  and Activity 01 add carries the rule "Change files only with the file-editing tools, so each change
  can be reviewed; never write files with shell commands.", which kept later tasks on the file tools.
- Copilot's `/speckit-*` skills can ask to run terminal commands that delete or rewrite files, such
  as `Remove-Item` on `constitution.md` or `plan.md`, or `.venv\Scripts\python -m ruff format`.
  Choose **Skip**, and Copilot makes the change with its edit tools instead.
