# Coordinator Checklist

For the client's training coordinator and IT team. Participants use **their organization's own Kiro or
GitHub Copilot license** on their own machines; the course provides the class repository (the course
materials and the lab code) and nothing else. Start two to three weeks before the workshop.

---

## Two to three weeks before

### Licenses and sign-in

- [ ] Each participant has a working license for the tool they'll use:
  - **Kiro:** an organization plan, signed in through IAM Identity Center or the company's identity
    provider. The Free plan's 50 monthly credits aren't enough for the day.
  - **GitHub Copilot:** a Copilot Business or Enterprise seat on the GitHub account they'll sign in
    with in VS Code.
- [ ] Participants know to sign in with the **organization** account, not a personal one: an
  organization account carries the organization's data terms, policies, and approved models.

### GitHub accounts for the class repository

- [ ] Each participant has a GitHub account that can be given read access to a private repository
  outside your organization (the class repository). **Enterprise Managed User (EMU) accounts
  can't**; participants with EMU accounts use a personal GitHub account for the class repository
  (Copilot can stay signed in with the EMU account).
- [ ] Send the instructor the list of participants' GitHub usernames.

### Software and network

- [ ] IT installs before the workshop, or lets participants install in class with the instructor: Git,
  Python 3.11 or later from python.org with its `py` command (the Python install manager provides it,
  and so does the older full installer's launcher), and the Kiro IDE (not only the Kiro for VS Code
  extension) or VS Code with the Python and Ruff extensions. Each lab folder installs its own packages
  with pip; nothing else is installed.
- [ ] The network allows HTTPS to: `github.com` (sign-in and the class repository's page),
  `release-assets.githubusercontent.com` (GitHub release files: the class files), `www.python.org`
  (Python, if participants install it in class), `pypi.org` and `files.pythonhosted.org` (packages),
  and the tool's own services and extension marketplace:
  - **Kiro:** the domains on Kiro's
    [Firewalls, proxies, and data perimeters](https://kiro.dev/docs/privacy-and-security/firewalls/)
    page, including `open-vsx.org` and `openvsx.eclipsecontent.org` for extensions;
  - **Copilot:** the domains in GitHub's
    [Copilot allowlist reference](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)
    and VS Code's [common hostnames](https://code.visualstudio.com/docs/setup/network#_common-hostnames),
    including `marketplace.visualstudio.com` for extensions.
- [ ] Optional, for the bonus Activity 05 (opening a real pull request): each participant can create a
  private repository in their own GitHub account, or you provide an empty repository each participant
  can push to; git over HTTPS to `github.com` works through the proxy. Without it, participants skip
  Activity 05.
- [ ] If TLS inspection is in place, participants get the proxy's root certificate file, for pip's
  `PIP_CERT` setting: pip 24.2 and later also trusts the Windows certificate store, but a lab folder's
  `.venv` made with Python 3.11 starts with an older pip.
- [ ] If PyPI is blocked and a package mirror exists, participants set `PIP_INDEX_URL` to it.

### Policy the instructor needs

The governance part of every module refers to your organization's own rules. Send the instructor:

- [ ] the AI-use policy that applies to software engineers (what may go into a prompt, approved tools);
- [ ] the approved-model list, and whether automatic model selection (Auto) is allowed;
- [ ] for Kiro: the admin settings for approved models, MCP servers, content use, and code references,
  and whether Kiro reviewer (in preview) may be used: it reviews with one fixed model, and an
  administrator can't turn it off during the preview;
- [ ] for Copilot: the organization's model policies, content exclusions, whether Copilot code review
  is enabled, and whether Copilot approvals can count toward required approvals;
- [ ] for Copilot: the Copilot Memory policy for user preferences and for repository memory;
- [ ] for Copilot: whether the enterprise requires skills to come from plugins (the
  `strictPluginOnlyCustomization` managed setting); the Copilot track's Spec Kit commands are skills in
  each lab folder's `.github/skills/` folder, so the labs need those workspace skills allowed;
- [ ] how code review and approvals are recorded in your teams today (tickets, pull requests).

---

## One week before

- [ ] Email participants the optional *Pre-Read: Responsible AI Use* PDF. Participants do no setup
  before the workshop.
- [ ] Confirm the room or meeting link, and that participants can share a screen.

---

## On the day

- The first hour is setup, guided by the instructor: participants accept their invitation to the class
  repository if they haven't yet, and run the setup check, which runs the lab code's tests on their
  machine.
- Participants work alone, each in their own tool, in folders on their own machine; no lab creates a
  GitHub repository or pull request, except the optional bonus Activity 05.
