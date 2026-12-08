# Deployment Guide: AI-Driven Development Lifecycle (AIDLC)

Students bring their own Kiro or Copilot license; the course provides only the class repository.

> **Start two to three weeks ahead.** Send the client's coordinator the
> [Coordinator Checklist](../setup/COORDINATOR-CHECKLIST.md) and the pre-read PDF, and collect the
> students' GitHub usernames.

---

## What a deployment creates

| Repository | From | Who uses it |
|---|---|---|
| `training4programmers/<CLASS_REPO>` (private) | this whole repository, plus a release that holds the class zip, `aidlc-class.zip` | students read it in the browser and work from the class zip, in each activity's `end` folder (and a demo's `live` folder to follow it); you run the demos from the same zip |

The activities and demos need no repository of their own.

The class zip is this repository without the files that build, check, or deploy the course and
without the instructor guides, which `courseware/utils/release-exclude.txt` lists: `.claude`, the root
`.github`, `AGENTS.md`, `CLAUDE.md`, the standards, the validations, the build tools, the base apps
(`courseware/apps`, which the stage folders are copied from), `courseware/instructor` (this guide
and the Teaching Guide), and the decks' PowerPoint copies (`courseware/slides/pptx`; the PDFs
stay). An assistant opened on a stage folder in the extract finds none of them. Its files sit at the
zip's root, so the folder a student extracts to is the class folder, and what this repository keeps
in `courseware` sits at that root too: the class folder holds `activities`, `demos`, `docs`,
`setup`, and the rest directly (`$HOME\aidlc-class\activities\…`). `courseware/utils/build_site.py`
lays it out that way. The course's pages (the README files, docs, demos, activities, slides, outline,
and setup guides) are in it as HTML, not as Markdown: each `README.md` is an `index.html` and every
other page `<name>.html`, in the same folder, with the links between them working offline. Every page
has a menu of the course, a list of its headings, and a search box, and its code is highlighted; the
pages' CSS, script, and search index are in `site`. The class folder's `index.html` opens the course
in a browser. The stage folders keep their Markdown, since students and the assistants work on those
files. To look at the zip
before you deploy, build it from committed `main` (the script needs `uv`):

```bash
bash courseware/utils/release.sh "$HOME/aidlc-class.zip"
```

The class repository holds exactly one commit on `main`, `initial commit`, and one release,
`class-files`, whose only file is the class zip. A redeploy replaces an outdated class repository with
a fresh single commit (force push) and a new release, and leaves an up-to-date one alone. Deploy before
block 0: students get the class files once, in block 0, so a later redeploy doesn't reach their
folders.

---

## Before you start

1. Commit everything on `main` here; the script deploys committed `main` only.
2. Run the validations and keep them green:

   ```powershell
   uv run --project courseware/validations pytest courseware/validations
   ```

   They include the generated PDFs: a deck or outline PDF that doesn't match its Markdown, or a
   clipped slide, fails `test_generated.py`. Rebuild with that folder's `utils/convert.ps1` (Docker
   Desktop running), split any slide it still names, and commit the PDFs.

3. Sign in to the GitHub CLI as an owner of `training4programmers` (`gh auth status`), and set your
   git identity (`git config user.name`, `git config user.email`). The script commits under that
   identity and stops if either value is unset.

---

## Step 1: Deploy

From the repository root, in Git Bash (or any bash):

```bash
CLASS_REPO=20261208_aidlc-workshop bash courseware/utils/deploy.sh
```

Name the class repo `<YYYYMMDD>_aidlc-workshop` after the delivery date. The script prints the
repository's URL, visibility, and its counts of commits and releases. When it creates or replaces the
class repo, it also replaces the release with one that holds the new class zip, and starts that repo's
validations workflow.

In Claude Code, `/deploy-course class=training4programmers/<CLASS_REPO>` runs the same script with
the checks around it. It validates the exact commit it will deploy, builds the class zip from it and
reports what's inside, and shows what will happen to the class repo, all without changing anything.
It deploys only when you confirm, then checks that the release holds the zip it built (the build is
reproducible, so the release's SHA-256 digest must match).

---

## Step 2: Give students access

- In **training4programmers**, give students read access to the class repo (add them as outside
  collaborators with **Read** on that one repository, or through a team with read access). Students
  need nothing else on GitHub.
- Invitations can go out the week before; anyone missing is added in block 0.

### EMU fallback

A managed user (EMU) account can't be invited to repositories outside its enterprise, so it can't open
the class repo. The student uses a personal GitHub account for the class repo; on the Copilot
track, Copilot stays signed in with the EMU account.

---

## Step 3: Prepare the stage folders

Students work in each activity's `kiro\end` and `copilot\end` folders, and you run each demo in its
`kiro\live` and `copilot\live` folders. Each folder gets its own `.venv` from the Python on the
machine, with its packages from pip and the folder's `requirements.txt`; no uv. Prepare them from the
class zip as in the Teaching Guide's [Before class](TEACHING-GUIDE.md#before-class).

`courseware/utils/sync_stages.py` builds each activity's `begin` and `end` folders and each demo's
`start` and `live` folders from the base apps and the final stages (`solution` and `completed`). After
you change a base app or a final stage, rebuild the other stages, run the validations, commit, and
deploy again:

```powershell
uv run --project courseware/validations python courseware/utils/sync_stages.py
```

Every app copy pins its packages in the same `requirements.txt` as its base app. After you change a
dependency or its version in a base app's `pyproject.toml` (and the same file in that app's final
stages), regenerate the pins before you rebuild the stages. `pin_requirements.py` resolves them with uv,
with no package released after the course's cutoff date, and writes the file into the base app and
every final stage built from it:

```powershell
uv run --project courseware/validations python courseware/utils/pin_requirements.py
```

---

## Step 4: Rehearse as a student

Work through Activities 01 to 04 once in each tool, each in its `end` folder from the class zip, following
the track READMEs as written. Note anything that differs from the READMEs (labels, defaults, output)
and fix the course before the delivery.

---

## On the day

1. Block 0: check who can't open the class repo and give them read access, on the repository's
   **Settings > Collaborators and teams** page or with the GitHub CLI:
   `gh api -X PUT repos/training4programmers/<CLASS_REPO>/collaborators/<username> -f permission=pull`.
   If you gave access through a team, add them to that team instead.
2. Watch the room's setup check results; the common failures are in the
   [Teaching Guide's watch-outs](TEACHING-GUIDE.md#watch-outs).

---

## After the course

Remove the students' access to the class repository, and archive it.

---

## Related

- [Teaching Guide](TEACHING-GUIDE.md)
- [Setup Instructions](../setup/SETUP-STUDENT-MACHINES.md) and the [Coordinator Checklist](../setup/COORDINATOR-CHECKLIST.md)
