# Setup Instructions for AI-Driven Development Lifecycle (AIDLC)

The workshop runs on your own machine, in the AI tool you already use: **Kiro**, or **VS Code with
GitHub Copilot and GitHub Spec Kit**. The instructor guides setup in the first hour of class. Your
training coordinator prepares licenses, accounts, software, and network access beforehand with the
[Coordinator Checklist](COORDINATOR-CHECKLIST.md).

---

## In class: get access to the class repo

1. Give the instructor your GitHub username if you haven't already.
2. Accept the invitation to the class repo in **training4programmers** (in your email or on
   GitHub.com).

---

## In class: check your setup

The class files are in `$HOME\aidlc-class`, which holds `index.html` (open it in a browser to read the
course offline), the `activities` and `demos` folders you work in, and the rest of the course.

1. Check your machine, your tool, and Activity 01's folder for your track:

   ```powershell
   cd $HOME\aidlc-class\setup
   py check_setup.py --track kiro
   ```

   Use `--track copilot` on the Copilot track. The check runs with the Python that `py` starts, the
   one each lab folder's `.venv` will use, and needs 3.11 or later. **Expected:** `All checks passed.`

2. Open Activity 01's folder for your track in your tool: choose **File > Open Folder** in Kiro or VS
   Code, and open `$HOME\aidlc-class\activities\01-orient-the-assistant\kiro\end` (or
   `copilot\end`). Trust the folder when asked. Activity 01's first task sets up the folder's
   `.venv` and runs its tests.

---

## The class files

`$HOME\aidlc-class` holds the course materials and the folders you work in. Read the activities in a
browser, from its `index.html` or on GitHub.com. Each activity runs in its own `kiro\end` or
`copilot\end` folder, which starts from the previous activity's solution, so you start every activity
from the same place whether or not you finished the last one. **Open only one `end` folder (or a demo's `live` folder) in Kiro or VS
Code, never `$HOME\aidlc-class` itself or any folder above a stage folder:** the assistant reads
everything in the open folder, including the solutions, and its suggestions would stop being your own
work. As the course moves on, open each demo's or activity's folder from it directly in your tool.

---

## Following the demos

Each demo runs in its own folders, so you can follow one in your tool, at your own pace or after class.
Open the demo's `kiro\live` or `copilot\live` folder (for example,
`$HOME\aidlc-class\demos\01-orient-the-assistant\kiro\live`), run the two setup commands there once
(Module 1's [Your Lab Environment](../docs/module-01-from-sdlc-to-aidlc/01-your-lab-environment.md#commands)
gives them), and follow the demo's README. Its `completed` folder shows where the demo ends. It's
optional: the activities don't use the demo folders.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| The class repo's page shows **404** | Sign in to GitHub.com with the account whose username you gave the instructor, and accept its invitation; if there's none, ask the instructor |
| `py` isn't recognized | Use `python -m venv .venv` in place of `py -m venv .venv`, and `python check_setup.py` for the setup check; `python --version` must show 3.11 or later |
| The setup check reports a Python older than 3.11 | Install Python 3.11 or later from python.org, delete the folder's `.venv`, and run the two setup commands again |
| The pip install in an activity or demo folder fails on a path that's too long | Move the class files to `$HOME\aidlc-class` itself, not a folder nested deeper |
| pip reports a certificate error | Set `$env:PIP_CERT` to your proxy's root certificate file (IT has it), then retry; pip 24.2 and later also trusts the Windows certificate store, but a `.venv` made with Python 3.11 starts with an older pip |
| pip can't reach PyPI | Set `$env:PIP_INDEX_URL` to your company's mirror (`https://<your mirror>/simple`), then retry |
| Kiro or Copilot answers but can't see the code | Open the `end` folder itself, not its parent |
| `/speckit-…` commands don't appear | Check the open folder is a `copilot\end` folder with `.github\skills\`; reload the VS Code window |
| A `/speckit-…` command can't run its Python script | Run the two setup commands in the open folder (they create `.venv\Scripts\python.exe`, which the skills call), then retry |
| Copilot uses the wrong account | **Accounts** menu: sign out, sign in with the account holding your organization's seat |

---

## Permissions

- The class repo is read-only for students. After the course it's archived and your access to it ends.
- Use only synthetic data in the lab folders and your prompts, as the labs do.
