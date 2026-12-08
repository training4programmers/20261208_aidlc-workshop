---
name: deploy-course
description: Release one delivery of the AIDLC workshop. The whole courseware repository at committed main goes to the class repo, the only repo a delivery uses, and the class zip students download goes to its release, through courseware/utils/deploy.sh and the course-deployer agent. Asks for the class repo when it isn't known, shows a plan that changes nothing (the validations on the exact commit, generated PDFs included, and the class zip built from it), deploys only after the user confirms it, and verifies that the published zip is the one the plan built.
argument-hint: "[class=<org>/<repo>] [visibility=private|public]"
disable-model-invocation: true
---

# Deploy the course

Arguments: `$ARGUMENTS`

You coordinate; the `course-deployer` agent (`.claude/agents/course-deployer.md`) does the git and
GitHub work. A deployment can replace an existing class repo with a force push, so nothing is pushed
until the user confirms the plan in this run. An approval from an earlier run doesn't carry over.

## 1. Work out the target

| Setting | Comes from | If missing |
|---|---|---|
| Class repo, `<org>/<name>` | `class=`, or a repo the user named earlier in this conversation | ask |
| Visibility, if the script creates the repo | `visibility=` | `private` |
| Commit message | `message=` | `initial commit` |

Read `.claude/deploy/history.jsonl` if it exists (git-ignored; one JSON line per earlier deployment).
Its entries are candidates to offer, never answers.

If the class repo is missing, ask for it before anything else. The Deployment Guide names it
`training4programmers/<YYYYMMDD>_aidlc-workshop`, after the delivery date. With two or more class repos
in the history, ask with AskUserQuestion and offer the most recent (the user types a new one under
Other). Otherwise ask in plain text, mention the naming pattern and any repo from the history, and wait
for the answer. A name without an owner is incomplete; ask for the owner too.

Never fall back to the defaults built into `deploy.sh` for the class repo or its organization.

Older history entries have `apps_org` and `starter` fields, from deliveries that made template
repos the course no longer uses; ignore those fields and don't offer them as targets.

## 2. Plan

Launch the agent with `subagent_type: "course-deployer"` and wait for its report:

```text
Mode: plan
Class repo: <org>/<name>
Visibility: <private|public>
Commit message: <message>
```

## 3. Confirm

Show the plan: the source commit, uncommitted changes that won't be deployed, whether `main` is
pushed, the validations result, the class zip (size, files, pages, top level), the class repo's
action, and the warnings.

- If the plan lists a stop condition, report it with the fix (commit first, `gh auth refresh -s
  workflow`, run `gh auth login` as an organization owner, correct the repo name) and stop. Don't offer
  to deploy past it. When `test_generated.py` fails, a deck's or the outline's PDF is older than its
  Markdown, or a slide is clipped: the fix is to rebuild with that folder's `utils/convert.ps1`
  (Docker Desktop running), split any slide the test still names, run the validations, commit, and
  push, then run this skill again.
- Otherwise ask with AskUserQuestion, options **Deploy** and **Cancel**. The question names the source
  commit and the class repo with its action. Spell out a `replace` (the commits it discards), a
  `create` (its visibility), or a `fill` (an existing empty repo), and any uncommitted or unpushed
  work that won't be deployed.
- If the plan found templates from earlier deliveries, list them as left alone. Archiving or deleting
  them is the user's decision; don't offer to do it.

## 4. Deploy

On **Deploy**, launch the agent again with the same target plus the confirmed commit and action:

```text
Mode: deploy
<the plan brief's lines>
Confirmed source: <short sha>
Planned action: <action>
Planned zip: <the class zip's sha256 from the plan>
```

On **Cancel**, stop and say nothing was pushed.

## 5. Record and report

After a deploy attempt (not after a cancelled plan), append one line to `.claude/deploy/history.jsonl`,
creating the folder if needed:

```json
{"date": "<UTC ISO 8601>", "source": "<sha>", "class": "<org>/<name>", "action": "<action>", "zip": "<sha256>", "validations": "<conclusion or running>", "result": "<ok or failed>"}
```

Report in a few lines: the outcome, the class repo's URL and action, the verification (whether the
published zip's digest matches the plan's build), and its validations run. Then name the next steps in `courseware/instructor/DEPLOYMENT-GUIDE.md`: giving
students read access to the class repo (Step 2), and, when the class repo was created or replaced,
preparing the stage folders from the new class zip (Step 3, the Teaching Guide's *Before class*). Don't
take those steps unless the user asks.
