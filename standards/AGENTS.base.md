<!--
  SHARED COURSEWARE STANDARDS: the reusable [PATTERN] base for every course in this
  training program. It is combined with a per-course AGENTS.course.md to produce each
  repo's AGENTS.md (run standards/utils/assemble.sh or standards/utils/assemble.ps1).

  Edit CROSS-COURSE conventions here. Edit COURSE-SPECIFIC values in AGENTS.course.md.
  Never edit the generated AGENTS.md directly.

  This base states conventions that hold ACROSS courses and defers concrete structure
  (folder shapes, numbering scheme, how demos and activities relate, theme(s)) to the
  per-course profile. Courses differ: some group docs into module folders, others number
  them flat; some ship one demo per activity, others a single reference app the activities
  build. Read the course profile above for THIS course's specifics; where the profile and
  this base disagree, the profile wins.

  This folder is intended to become a git submodule shared across courses; see
  standards/README.md for how to promote it.
-->

## How the material is organized (the artifact model)

A course in this program is one body of material seen through a few artifact types. **They are
cross-referenced, not independent**: a change to one usually implies a change to others. Not every
course uses every artifact; the course profile says which exist and where they live.

| Artifact | Typical folder | Audience | Purpose |
|----------|----------------|----------|---------|
| **Docs (topics)** | `courseware/docs/` | Student (reference) | The prose "textbook", one chapter per topic |
| **Slides** | `courseware/slides/md/` | Instructor (projected) | The lecture spine, one deck per outline section |
| **Demos** | `courseware/demos/` | Instructor (performs) | Runnable code shown live: per-activity demos or a single reference app (the profile says which) |
| **Activities** | `courseware/activities/` | Student (does) | Hands-on exercises that apply the docs |
| **Assessments** | `courseware/assessments/` | Both | End-of-module formative checks (one exit ticket per module) |
| **Teaching guide** | `courseware/TEACHING-GUIDE.md` | Instructor | Day-by-day flow and the section→demo→activity map (*only if the course has one*) |

### The relationship graph

- **`docs/README.md` is the docs' table of contents.** It lists every chapter in reading order. When
  you add, remove, or renumber a chapter, update it in the same change. Whether chapters are numbered
  flat or grouped into module folders is set by the course profile. Docs are typically **not** referenced
  by number from anywhere else, so renumbering usually touches only the files themselves and this index.
- **`slides/README.md` and `outline/README.md` are the tables of contents for those folders** (parallel
  to `docs/README.md`). `slides/README.md` maps each deck to its outline section; `outline/README.md`
  lists the outline's sections. They describe folder *content*, distinct from the `slides/utils/` and
  `outline/utils/` READMEs, which document the build pipeline. Adding, removing, or renumbering a slide
  deck or an outline section means updating the matching folder README in the same change.
- **Demos and activities teach the same ideas.** *How* they relate is course-specific: some courses pair
  a self-contained demo one-to-one with each activity (same concept, taught on *different content* per
  the profile's themes); others provide a **single reference app** that the activities build up
  incrementally. Follow the course profile: keep whatever pairing and **theme(s)** it names, and don't
  cross themes the profile says to keep separate.
- **Activities may be cumulative, standalone, or a mix**; the course profile says which. **Where a
  cumulative chain exists, each step continues from the previous step's finished state** (whether that is
  a previous activity's `solution/` folder or the shared reference app). **Preserve that chain when
  editing**: a change to an early step ripples forward. Where the profile uses `begin/`/`end/`/`solution/`
  folders, keep `## Stretch goal` sections **additive** (never reflected in `solution/`) so the next
  step's starting point is unaffected.
- **Assessments are keyed to modules, not days.** The `assessments/` suite is one **formative exit
  ticket per module**, indexed by its own `README.md`. Each ticket's questions are grounded in that
  module's docs, so a change to a module's chapters may mean updating its ticket. The number of tickets
  must match the number of modules the profile defines; keep the per-module framing (never "daily/per-day").
  Assessments are for-the-learner-first and **never graded or ranked**.
- **Index tables must agree.** Every index that lists shared material (the root `README.md` outline,
  `docs/README.md`, `activities/README.md`, and (where the course has them) `demos/README.md`,
  `slides/README.md`, `outline/README.md`, `assessments/README.md`, and the teaching guide) describes the
  same material. Treat divergence as a bug. Update only the indexes the course actually has.
- **Cross-link demos and activities back to the docs.** Each demo/activity README should end with a
  *Related reading* (or *Reinforces*) link to its paired doc chapter(s); each assessment ticket draws its
  questions from, and can link back to, its module's doc chapters.

## Writing style

- **Write for experienced readers.** Students are working developers; instructors are experienced
  trainers. Use plain, direct, professional prose, short paragraphs, and small runnable code blocks with
  results shown in `// comments`.
- **Assume the audience's stated starting point** (see the course profile): define jargon the first
  time it appears; don't assume knowledge the profile says they lack.
- **Every sentence earns its place.** Keep a sentence only if the reader needs it to do the task or to
  understand the concept. If deleting it loses nothing, delete it. Say each point once: no introduction
  that previews the body, and no recap that repeats it.
- **Instructor material is steps and facts.** Demo trails, prompt scripts, and guides say what to do,
  what to run, and what the result should be. They don't script what to say ("Say: …"), tell the
  instructor where to point or what to read aloud, explain why a step works as teaching ("key teaching
  beat", "that's the lesson"), or give classroom-management advice (praise, pacing, "protect the
  debrief").
- **Student material is instructions and outcomes.** Tasks, commands, **Expected:** results, and hints
  that solve a real sticking point. No praise or reassurance ("Nice work", "That's fine", "Don't
  worry"), no commentary on the course's design ("The refactor is the vehicle; the skills are…"), and no
  restating what the task already said.
- **No AI-style phrasing.** Avoid:
  - contrast setups used for effect: "It isn't X; it's Y", "X is the appeal, and it's also the trap";
  - slogans and aphorisms: "The cheapest steer is the one you never send", "Git is the safety net that
    never expires";
  - idioms and cute metaphors: "before your coffee's ready", "heroic diff", "stays in its lane", "that's
    a gift", "the payoff", "takes the pressure off", "rides along";
  - filler and signposting: "That's the point", "Here's the thing", "It's worth noting", "simply",
    "just";
  - intensifiers: "really", "actually", "truly", "exactly how";
  - rhetorical questions used as setups;
  - short declarative zingers: a brief sentence placed for punch rather than information, such as an
    opener ("No model wins on all four."), a closer ("The agent decided all of that."), a verdict
    ("That's the bug."), a maxim ("The issue *is* the brief."), or a fragment ("Not two of those.").
    Fold the point into the sentence that explains it, or cut it. Short sentences that state a specific
    fact or give an instruction are fine.
- **No em dashes.** Use a colon, a semicolon, commas, or parentheses, or split the sentence.
  Contractions are fine.
- **Code comments are different.** Comments and Javadoc in lab code explain intent and the non-obvious
  why, fully. This section governs prose, not code.
- **Windows-first platform voice** (see *Platform & tooling* below).

## Authoring conventions per artifact

Match the existing template exactly when adding a new file. The quickest and most reliable way to conform
is to **copy the nearest existing sibling and adapt it**. The profile names the concrete scheme, but the
files on disk are the ground truth.

### Doc chapter (`courseware/docs/…`)
- Single H1 title. Prose-first "textbook chapter" with `##`/`###` structure and `---` horizontal rules
  between major sections.
- Many small, focused fenced code blocks; show output/results as `// comments`.
- **No YAML front matter and no images.** End with a `## Summary` bullet list, and put nothing else
  after the body: no *Best Practices* or *Common Mistakes* sections restating it.
- File it under the numbering scheme the profile defines (flat `NN_topic-slug.md`, or `MM-topic-slug.md`
  inside a module folder) and add it to `docs/README.md` in reading order.

### Activity (`courseware/activities/…`)
- Follow the course profile's activity format. Two common shapes:
  - **Project-folder activities:** a folder with `README.md`, `package.json`, and `begin/`/`end/`/
    `solution/` directories (students work in `end/`; `begin/` is a pristine copy; `solution/` is the
    finished result). Cumulative activities inherit the previous activity's `solution/` as their `begin/`.
  - **Instruction-file activities:** a single `activity_NN.md` of steps that students carry out against a
    shared or scaffolded project (the finished reference living in the course's demo app).
- Optional `## Stretch goal` sections are **additive and must not be reflected in any committed `solution/`**.
- Content uses the **theme(s)** named in the course profile.

### Demo (`courseware/demos/…`)
- A runnable project the instructor performs, using the **theme** named in the course profile. Depending
  on the profile this is either **one self-contained project per activity** (mirroring that activity's
  concept) or **a single reference application** the activities build toward. Include a `README.md`
  (concept + the demo steps + how it relates to the activities, and a *Related reading* link to the doc)
  and keep it runnable (`npm start` / `ng serve`, and any tests green).

### Exit ticket (`courseware/assessments/module-NN-exit-ticket.md`)
- **One per module** (`NN` = the module number), plus an `assessments/README.md` indexing the suite. The
  count of tickets must equal the number of modules the profile defines.
- **Formative and non-punitive:** ~5 minutes, **not graded**, anonymous is fine. Never rank or score.
- Structure: an H1 title (`# Module <N> Exit Ticket: <Module Title>`), a scope + `~5 minutes · Not
  graded` line, then **Quick Recap** (exactly 3 questions: a mix of multiple
  choice, short answer, and one "explain in your own words", all **grounded in that module's actual
  docs**, with no invented content), a **Muddiest Point** prompt, a **Connect It** prompt (tie to the
  learner's prior work or the course's running project), and a **collapsed Instructor Answer Key**
  (`<details>`) that, for open-ended questions, says *what to listen for* rather than one right answer.
- Follow *Writing style*. Run at the **end of each module**, not per day.

### Slide deck (`courseware/slides/md/NN-Section-Name-Slides.md`; see *The build pipelines*)
- YAML front matter (`title`, `subtitle`, `author`) → title slide.
- Authored in a plain, tool-agnostic convention that the pipeline's `preprocess.mjs` maps to Marp:
  `#` = section-divider slide (title only); `##` = content slide (bullets/code/tables beneath it are its
  body). You do **not** hand-write Marp front matter or `---` separators; the preprocessor adds them.
- **No `---` rules, no images**: headings alone drive slide breaks. Keep bullets terse.
- **All content must fit on its slide.** Marp does not shrink to fit, so content taller than the slide is
  clipped. The theme comfortably holds ~9 bullets or a ~16-line code block; split an overflowing slide
  into two `##` slides. Verify by eye after regenerating (the rendered PDFs are the check).
- **Code/terminal blocks** are styled by the theme as bordered, smaller-monospace boxes. Use normal
  fenced code blocks with a language tag.
- **One deck per outline section.** Name files so they sort in outline order; the pipeline merges PDFs
  in filename order.

## Platform & tooling

- **Primary teaching platform is Windows.** Terminal examples default to **PowerShell**.
- **Runnable folders are small npm projects.** Static folders serve with `http-server` (`npm start`);
  script folders run with Node (`npm start`); Angular/CLI projects use `ng serve` / `ng test`.
- **Containers run on Docker Desktop** for the build pipelines (Docker Engine is fine on Linux). The
  image definitions are named `Dockerfile`; the `convert.*` wrappers call `docker` directly and fail
  fast with a clear message if Docker is missing or not running. Do not reintroduce podman.
- **Line endings:** files executed *inside* the Linux build containers (`entrypoint.sh`, `*.mjs`,
  `convert.sh`, `Dockerfile`) are forced to **LF** via each `utils/.gitattributes`. Do not let them
  become CRLF.

## The build pipelines (md → pdf)

The course has two **containerized `md → pdf` toolchains**: one for **slides**
(`slides/utils/`) and one for the **outline** (`outline/utils/`). Both are **file-driven**, share a
`marpteam/marp-cli` base image, and are built and run the same way with Docker:

```bash
./convert.sh              # macOS/Linux: build image (first run) + convert
./convert.sh --no-build   # re-convert only
```
```powershell
.\convert.ps1             # Windows (PowerShell 7+)
.\convert.ps1 -NoBuild    # re-convert only
```

- **Slides:** `slides/md/*.md` → *(preprocess.mjs)* → Marp → `slides/pptx/*.pptx` + `slides/pdf/*.pdf`
  → a merged all-decks PDF (filename set by `COMBINED_NAME` in `slides/utils/entrypoint.sh`). Theme lives
  in `slides/utils/courseware.css`.
- **Outline:** `outline/md/*.md` → *(marked + puppeteer-core / headless Chrome)* → `outline/pdf/*.pdf`.
- **Generated `pptx`/`pdf` outputs are never hand-edited**; edit the Markdown source and re-run the
  pipeline. Docker Desktop must be installed and running.

## Working rules for an agent editing this repo

1. **The outline is the source of record.** Its PDF (which the root `README.md` links to) is
   **generated** from the outline Markdown via the containerized toolchain: edit the `.md` and
   regenerate; **never hand-edit the PDF.** `docs/README.md`, the root `README.md` outline, and the
   folder `README.md` indexes are the maps. Reconcile them last.
2. **Conform to the nearest sibling.** Copy an existing file/folder of the same type and adapt; do not
   invent a new structure. *Authoring conventions per artifact* plus the course profile are the checklist.
3. **Keep the index tables in sync.** Any add/remove/renumber of a doc, activity, demo, assessment,
   slide deck, or outline section means editing every index that lists it (only those the course has).
   Divergence is a defect. Keep exactly one assessment ticket per module and keep the framing per-module
   (not per-day).
4. **Preserve the theme(s)** the course profile names (and any separation it requires).
5. **Preserve any cumulative activity chain** the profile describes.
6. **Keep content current:** verify version-specific claims with a quick web check against the course
   profile's currency baselines.
7. **Never hand-edit generated outputs** (`pptx/`, `pdf/`, `AGENTS.md`); edit the source and re-run the
   pipeline or assembler.
8. **Follow *Writing style*:** plain and direct, no instructor scripts or teaching commentary, no
   AI-style phrasing; define jargon on first use.
9. **Renumbering docs** touches the files (and their module folders, if any) and `docs/README.md`; docs
   are not referenced by number/path elsewhere. Renumbering an activity/demo means renaming its folder/file
   and updating its README index (and keeping any demo↔activity numbering the profile requires aligned).

## Adapting the standards to a course

- **Course-specific values** (title, audience, day layout, themes, currency, the repo map, numbering
  scheme, how demos/activities relate, filenames) live in `AGENTS.course.md`. **Cross-course conventions**
  live here in `standards/AGENTS.base.md`.
- After editing either source, regenerate the combined `AGENTS.md` with `standards/utils/assemble` (see
  `standards/README.md`). `CLAUDE.md` imports the generated `AGENTS.md`; the Copilot instructions point at
  it; Codex, Grok, Cursor, Gemini and other tools read `AGENTS.md` natively.
- When re-deriving a sibling course, **re-build the repository map, numbering scheme, and demo/activity
  model from what is actually on disk**, because courses differ structurally. Do not carry over structure that
  isn't present, and update the course profile before assuming any layout.
