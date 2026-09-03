# Install the ICAIRE Workbench

Follow this file from an ICAIRE-supported agent runtime. The setup agent owns
the technical steps. An ICAIRE team member should only need to complete browser
authentication, answer onboarding questions, and use the installed skills. The
member does not install or operate BigBrain, Git, GitHub, Codex, or Claude setup
CLIs.

## Remote ICAIRE setup

ICAIRE Cortex is a hosted remote brain. The ICAIRE workbench uses the ICAIRE
Cortex MCP for ICAIRE pages, people, initiatives, meetings, and tasks.

This setup does not require:

- the BigBrain CLI;
- a local BigBrain checkout, database, index, or sync process; or
- a separate local brain runtime.

The required ICAIRE pieces are the workbench skills and an authenticated ICAIRE
Cortex MCP connection. Everyday-Skills is an optional companion pack, not an
ICAIRE prerequisite.

Any repository or package-manager commands below are setup-agent operations.
Do not ask an ICAIRE teammate to install or operate a BigBrain CLI, local brain,
GitHub CLI, or other setup tooling when the skills and MCP are already
provisioned.

## 1. Choose and confirm the runtime

The ICAIRE workbench supports **Codex and Claude Code**.
**Codex is the recommended, first-class setup** because it can install and
verify the ICAIRE MCP server from the working session and uses the workbench's
primary skill paths.

Claude Code is supported as a separate alternative. A normal Claude browser
chat or the Claude desktop app is not sufficient because this setup needs
local skills and MCP configuration.

> [!WARNING]
> **Claude Code requires extra manual setup.** Claude Code cannot install its
> own MCP servers from the agent session, so the setup agent/operator must
> complete the manual MCP registration and authentication steps in section 5.
> Claude Code also
> uses a different skills directory: `~/.claude/skills` instead of Codex's
> `${CODEX_HOME:-~/.codex}/skills`.

Confirm exactly one supported runtime before changing the machine:

### Codex (recommended)

```sh
codex --version
```

Also confirm the current Codex session can run shell commands and read local
files.

### Claude Code (alternative)

```sh
claude --version
claude doctor
```

Confirm that the current session can run shell commands and read local files.
If either command is unavailable, stop and help the user install or open Claude
Code. Do not continue from a normal Claude chat.

## 2. Install setup-agent tools automatically (setup agent/operator only)

Run this section only when the setup agent needs to obtain or authenticate the
workbench checkout. The agent should check for `git` and `gh`, install missing
tools automatically, and continue without asking the teammate whether it
should install them. An operating-system elevation prompt may still appear.

These tools are only for provisioning the workbench. They are not ICAIRE brain
dependencies, and the teammate does not need to install or operate them.
Never present the commands in this section as steps for the teammate.

### Windows PowerShell

```powershell
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  winget install --id Git.Git -e --source winget
}

if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
  winget install --id GitHub.cli -e --source winget
}
```

### macOS

```sh
command -v git >/dev/null || xcode-select --install
command -v gh >/dev/null || brew install gh
```

### Linux or WSL

```sh
if ! command -v git >/dev/null || ! command -v gh >/dev/null; then
  sudo apt-get update
  sudo apt-get install -y git gh
fi
```

Verify and continue:

```sh
git --version
gh --version
```

If the machine's package manager is unavailable, report that exact setup
blocker and use a pre-provisioned workbench checkout if one exists. Do not stop
for a routine install confirmation.

## 3. Provision the workbench checkout (setup agent/operator only)

Skip this section when the setup agent already has a current
`icaire-workbench` checkout or the ICAIRE skills have already been provisioned.
The setup agent may use the organization's existing Git access to obtain the
workbench. This is not a dependency that ICAIRE teammates need to manage.

```sh
mkdir -p ~/projects/ICAIRE

if [ -d ~/projects/ICAIRE/icaire-workbench/.git ]; then
  cd ~/projects/ICAIRE/icaire-workbench
  git pull --ff-only
elif [ -d ~/projects/ICAIRE/icaire-skills/.git ]; then
  mv ~/projects/ICAIRE/icaire-skills ~/projects/ICAIRE/icaire-workbench
  cd ~/projects/ICAIRE/icaire-workbench
  git remote set-url origin https://github.com/life-efficient/icaire-workbench.git
  git pull --ff-only
else
  cd ~/projects/ICAIRE
  gh repo clone life-efficient/icaire-workbench
  cd icaire-workbench
fi

git status -sb
```

If the workbench is private in the setup environment, the setup agent can use
the organization's normal GitHub authentication flow. Do not turn that into a
new requirement for every ICAIRE teammate.

## 4. Install the skills (setup agent/operator only)

The installer uses `README.md` as the catalog source of truth. It installs all
general-purpose skills first and installs role-specific skills only after the
team member's onboarding answers identify a function and the member confirms
the selection.

The setup agent should run the following from the workbench checkout:

### Codex (recommended)

```sh
cd ~/projects/ICAIRE/icaire-workbench
python3 scripts/install_icaire_skills.py --runtime codex
```

Codex discovers the installed links under `${CODEX_HOME:-~/.codex}/skills`.

### Claude Code (alternative)

> [!WARNING]
> Claude Code does not read Codex's skill directory. Install the selected
> skills separately under `~/.claude/skills`; placing them only under
> `${CODEX_HOME:-~/.codex}/skills` will leave them unavailable in Claude Code.

```sh
cd ~/projects/ICAIRE/icaire-workbench
python3 scripts/install_icaire_skills.py --runtime claude
```

The setup agent must not install every role-specific skill by default. After
onboarding and explicit confirmation, use the `icaire-skill-catalog` workflow
or rerun the installer with the exact selected README headings, for example:

```sh
python3 scripts/install_icaire_skills.py \
  --runtime codex \
  --role-section "Leadership / Programme"
```

Use `--runtime claude` for Claude Code. Verify the selected `SKILL.md` files
resolve into the current workbench checkout.

## 5. Add the ICAIRE Cortex MCP server (setup agent/operator only)

The MCP connection is the only ICAIRE brain connection required by the
workbench.

### Codex (recommended; setup agent/operator only)

The setup agent should let Codex own MCP registration and verification. These
commands are operator instructions, not member instructions. Do not ask the
teammate to install or operate the Codex setup CLI.

```sh
codex mcp add icaire \
  --url https://icaire-cortex-server-production.up.railway.app/mcp
codex mcp login icaire
codex mcp get icaire
codex mcp list
```

Open the resulting OAuth page for the teammate. Their only setup action is to
complete browser OAuth approval. Return to Codex, confirm the server is enabled,
and start a fresh Codex session so the full tool surface is available.

### Claude Code (alternative; manual operator path)

> [!WARNING]
> Claude Code cannot install its own MCP servers from the agent session. The
> setup agent/operator must manually run the following commands, then use Claude
> Code's `/mcp` menu to finish authentication. This is a runtime limitation,
> not a BigBrain or local-brain requirement. The commands remain operator-only;
> do not ask a nontechnical teammate to type them.

```sh
claude mcp add --transport http --scope user icaire \
  https://icaire-cortex-server-production.up.railway.app/mcp
claude mcp get icaire
claude mcp list
```

Open the `/mcp` menu in Claude Code as the setup agent/operator, select `icaire`,
and start authentication. Open the resulting OAuth link for the teammate. The
teammate only completes browser OAuth approval. After approval, start a fresh
Claude Code session and rerun `claude mcp get icaire` and `claude mcp list`.

## 6. Verify ICAIRE access

In a fresh session for the selected runtime, confirm the ICAIRE MCP tools are
available. Make harmless read calls in this order:

1. `me`
2. `read` for `index.md`
3. `filing_rules`
4. `tasks/list` for the authenticated member

The expected contribution surface also includes `search`, `query`, `list`,
`create_page`, `update_page`, `tasks/create`, and `tasks/update`. Tool names may
be normalized with underscores by the client.

If only part of the tool surface appears, perform targeted tool discovery
before reporting the server as incomplete. If `me` does not resolve to an
active ICAIRE member, stop and ask the ICAIRE administrator to create or
activate that member record.

Do not install, configure, or invoke a BigBrain CLI. Do not run local brain
indexing, sync, or health checks for ICAIRE.

## 7. Run team onboarding

After MCP verification succeeds, run the installed `icaire-team-onboarding`
skill for the authenticated member. It records the member profile and concrete
first tasks through the ICAIRE Cortex MCP, then matches the member's role and
expected workflows to the role-specific headings in `README.md`.

The setup agent should show the matched headings and skills, ask for explicit
confirmation, and install only the confirmed selections through
`icaire-skill-catalog` or `scripts/install_icaire_skills.py`. The teammate does
not need to run those commands or understand the local skill layout. After the
operator has provisioned the runtime and the teammate has completed browser
OAuth, the teammate's remaining actions are onboarding answers and use of the
installed skills.

## 8. Open the authenticated remote dashboard

The authenticated remote ICAIRE dashboard is the member-facing browser surface:

```text
https://icaire-cortex-server-production.up.railway.app/dashboard
```

Open this URL after MCP provisioning and let the teammate complete browser OAuth
when prompted. The remote dashboard is for remote ICAIRE pages, tasks, and
approved graph views. Local filesystem and file-registry Explorer features are
intentionally not part of this UI, and local paths or local brain roots must not
be shown or requested there. Do not direct a teammate to a local dashboard or
ask them to install a CLI to access the remote dashboard.

The installation is complete only when:

- the selected runtime is Codex or Claude Code, not a normal Claude chat;
- the general-purpose ICAIRE skills are installed and verified;
- any confirmed role-specific skills are installed and verified;
- the selected runtime shows the `icaire` MCP server;
- ICAIRE MCP OAuth is complete;
- the harmless MCP read checks succeed in a fresh session; and
- team onboarding has run for an active ICAIRE member.
