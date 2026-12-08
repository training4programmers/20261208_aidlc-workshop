# Activity 05: Open a Real Pull Request

## Objective

Put your change request ([CR](#glossary)) CR-2048 work on GitHub as a real pull request: the service as it was before CR-2048 on
`main`, your change on a branch, the description you drafted in Activity 04, and the repository's continuous integration
([CI](#glossary)) running on it. This activity is a bonus: do it in class if you finish Activity 04 early, or after
class. One README covers both tools.

## Prerequisites

- Activity 04's `end` folder for your track, with `notes/04-pr-description.md`.
- A GitHub account where you can create a private repository. If your organization doesn't allow
  course code in a personal account, ask your coordinator for an empty repository you can push to,
  and use its uniform resource locator ([URL](#glossary)) in Task 1, with your user name and `@` before `github.com`.
- Git on your PATH, which the setup check confirmed.
- After class, your access to the class repo ends: open this page in your browser from
  `$HOME\aidlc-class\activities\05-open-a-real-pull-request\index.html`.

## Skills Practiced

- Opening a pull request a reviewer can check against its approved spec
- Reading a pull request's changed files as a reviewer sees them
- Reading CI results on a pull request

## Instructions

Do this work in your Activity 04 `end` folder (`kiro\end` or `copilot\end`), open in your tool. Unlike
the other activities, this one runs git in the terminal. In the commands, replace `<track>` with
`kiro` or `copilot`, and the other `<...>` values with yours.

**Time:** about 20 minutes.

### Task 1: Create the repository and push `main` (8 min)

1. On GitHub.com, create a private repository named `aidlc-payments` in your account, with no README,
   `.gitignore`, or license, so it starts empty.
2. In GitHub's email settings, copy your `noreply` address. A push of commits that carry a private
   email address can be blocked.
3. In your tool, open
   `$HOME\aidlc-class\activities\04-own-the-pull-request\<track>\end`, and delete the
   `review` folder in the editor: the teammate's pull request isn't part of yours.
4. In a terminal in that folder, start a repository and commit the service as it was before CR-2048.
   `--work-tree` takes the files from Activity 03's `begin` folder without copying them:

   ```powershell
   git init -b main
   git config user.name "<your name>"
   git config user.email "<your noreply address>"
   git --work-tree="$HOME\aidlc-class\activities\03-tasks-and-implementation\<track>\begin" add -A
   git commit -m "Payments service before CR-2048"
   ```

5. Push `main`. The user name before `@github.com` in the URL tells Git which account to sign in as:

   ```powershell
   git remote add origin https://<you>@github.com/<you>/aidlc-payments.git
   git push -u origin main
   ```

**Expected:**
- Git may warn that line feed ([LF](#glossary)) will be replaced by carriage return and line feed
  ([CRLF](#glossary)); the warnings don't change the commit.
- Git Credential Manager asks you to sign in as `<you>` in a browser window, unless that account's
  credential is already stored.
- The repository shows the service's files, and its **Actions** tab shows a CI run on `main` that
  passes.

### Task 2: Push your change on a branch (5 min)

1. Create the branch, commit the folder as it is now, and list what the commit holds:

   ```powershell
   git switch -c cr-2048-daily-limit
   git add -A
   git commit -m "CR-2048: Daily outbound transfer limit"
   git show --stat
   ```

2. Read the list against [the change](../04-own-the-pull-request/README.md#the-change) in Activity 04,
   then push:

   ```powershell
   git push -u origin cr-2048-daily-limit
   ```

**Expected:**
- The commit holds the files in Activity 04's change list, the tasks file, and the notes, and nothing
  from `.venv` or a database.
- The push prints a link to create a pull request for `cr-2048-daily-limit`.

### Task 3: Open the pull request and read it as a reviewer (7 min)

1. Open the link the push printed, and create a pull request from `cr-2048-daily-limit` into `main`.
   Replace the template text in the description with your `notes/04-pr-description.md`.
2. Open the pull request's changed files and read them against your self-review: the same files, and
   nothing you didn't review.
3. Open the CI check on the pull request and read its log: each step in `.github/workflows/ci.yml`
   (Ruff, the format check, the tests, and the approved-dependency check).
4. On the Copilot track, request a review from Copilot in the pull request's **Reviewers** list, and
   triage each comment with
   [Activity 04's table](../04-own-the-pull-request/README.md#triage-for-every-ai-finding).

**Expected:**
- The CI check passes, with 53 tests. A failing step's log names the file (and, for a test, the
  line): fix it in the editor, run `.venv\Scripts\python -m pytest -q`, then commit and push:

  ```powershell
  git add -A
  git commit -m "Fix CI"
  git push
  ```

- Where your seat or your organization's policy doesn't allow code review, Copilot isn't in the
  **Reviewers** list; read the changed files yourself instead.
- In a team, a second person approves before the pull request merges. In your own repository, merging
  it yourself or leaving it open changes nothing else.

When you're done, email your instructor.

## Reference

- Concepts: [Accountability and Self-Review](../../docs/module-04-owning-the-pull-request/01-accountability-and-self-review.md),
  [Automated Checks with GitHub Actions](../../docs/module-04-owning-the-pull-request/03-automated-checks-with-github-actions.md),
  and [Governance: Mandatory Review, Prompt Injection, and Permissions](../../docs/module-04-owning-the-pull-request/05-governance-review-prompt-injection-and-permissions.md)
- Your description and self-review: [Activity 04](../04-own-the-pull-request/)

## Glossary

- **CI** (continuous integration): running a repository's checks automatically on every push and pull request. In the lab services, `.github/workflows/ci.yml` runs Ruff, the format check, the tests, and the dependency check.
- **CR** (change request): a documented request to change a system's behavior, with its business rules and scope, such as CR-2048 on the Payments service.
- **CRLF** (carriage return and line feed): the two-character line ending Windows uses.
- **LF** (line feed): the one-character line ending Linux and macOS use; the class files use it too.
- **URL** (uniform resource locator): a web address, such as the address of your GitHub repository.
