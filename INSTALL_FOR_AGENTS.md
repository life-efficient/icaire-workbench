# Install the ICAIRE Workbench

Follow this file exactly. Own the setup end to end, run the technical steps for
the user, and keep the interaction non-technical. The user should only need to
approve operating-system prompts, complete browser authentication, and perform
the explicitly marked Claude Code steps.

## 1. Choose and confirm the runtime

The ICAIRE workbench supports **Codex and Claude Code**.
**Codex is the recommended, first-class setup** because it can install and verify the ICAIRE
MCP server from the working session and uses the workbench's primary skill and
automation paths.

Claude Code is supported as a separate alternative. A normal Claude browser
chat or the Claude desktop app is not sufficient because this setup needs
terminal access, local skills, and MCP configuration.

> [!WARNING]
> **Claude Code requires extra manual setup.** Claude Code cannot install its
> own MCP servers from the agent session, so the user must complete the manual
> MCP registration and authentication steps in section 6. Claude Code also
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

## 2. Detect the operating system and install prerequisites

Run the appropriate path below. Do not ask the user to install Git or GitHub
CLI manually when the package manager can do it.

### Windows

From PowerShell, check and install Git for Windows and GitHub CLI:

```powershell
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  winget install --id Git.Git -e --source winget
}

if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
  winget install --id GitHub.cli -e --source winget
}
```

If either package was installed, close and reopen the terminal so `PATH` is
refreshed.

> [!WARNING]
> **Claude Code on native Windows needs additional setup.** Continue in Git
> Bash, not Command Prompt. If Claude Code cannot find Git Bash, set
> `CLAUDE_CODE_GIT_BASH_PATH` manually in PowerShell before restarting Claude
> Code.

```powershell
$env:CLAUDE_CODE_GIT_BASH_PATH="C:\Program Files\Git\bin\bash.exe"
[Environment]::SetEnvironmentVariable(
  "CLAUDE_CODE_GIT_BASH_PATH",
  "C:\Program Files\Git\bin\bash.exe",
  "User"
)
```

Verify Git and GitHub CLI in the reopened terminal. Also verify the selected
agent runtime:

```sh
git --version
gh --version
codex --version   # Codex setup
claude --version  # Claude Code setup
```

Only run the line for the selected runtime. If `winget` is unavailable, open
the official Git for Windows and GitHub CLI install pages for the user, let
them complete those installers, then reopen the terminal and verify again.

### macOS

```sh
command -v git >/dev/null || xcode-select --install
command -v gh >/dev/null || brew install gh
git --version
gh --version
```

### Linux or WSL

Install `git` and `gh` with the system package manager when either is missing,
then verify:

```sh
git --version
gh --version
```

## 3. Authenticate GitHub with the device flow

Check the current authentication state:

```sh
gh auth status
```

If the machine is not authenticated, start GitHub's web/device OAuth flow:

```sh
gh auth login --hostname github.com --git-protocol https --web --clipboard
```

Keep the command running. Clearly show the user the one-time device code and
the authorization link printed by GitHub CLI. Open that link for them when the
runtime can open a browser. Ask only that they enter or confirm the displayed
code and approve the device. Never ask for a password, personal access token,
or manually configured Git credentials.

After the user approves the device, finish and verify:

```sh
gh auth setup-git
gh auth status
git ls-remote https://github.com/life-efficient/icaire-workbench.git >/dev/null
```

Do not continue until private-repository access succeeds.

## 4. Clone or update the workbench

Run these commands in Git Bash on Windows, or the normal shell on macOS/Linux:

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
elif [ -d ~/projects/icaire-skills/.git ]; then
  mv ~/projects/icaire-skills ~/projects/ICAIRE/icaire-workbench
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

## 5. Install the skills

Clone or update the public companion skill pack first:

```sh
mkdir -p ~/projects
if [ -d ~/projects/Everyday-Skills/.git ]; then
  cd ~/projects/Everyday-Skills
  git pull --ff-only
else
  cd ~/projects
  gh repo clone life-efficient/Everyday-Skills
fi
```

Read `~/projects/Everyday-Skills/INSTALL_FOR_AGENTS.md` and apply the path for
the selected runtime. Do not silently apply instructions for another runtime.

### Codex (recommended)

Codex discovers personal skills under `${CODEX_HOME:-~/.codex}/skills`.
Install the ICAIRE skills there:

```sh
cd ~/projects/ICAIRE/icaire-workbench
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$CODEX_HOME/skills"

for skill_dir in skills/*; do
  test -f "$skill_dir/SKILL.md" || continue
  skill_name="$(basename "$skill_dir")"
  target="$CODEX_HOME/skills/$skill_name"
  rm -rf "$target"
  cp -R "$skill_dir" "$target"
  printf 'Installed %s\n' "$skill_name"
done
```

Verify:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
test -f "$CODEX_HOME/skills/icaire-team-onboarding/SKILL.md"
test -f "$CODEX_HOME/skills/icaire-whats-next/SKILL.md"
test -f "$CODEX_HOME/skills/icaire-check-update/SKILL.md"
```

### Claude Code (alternative)

> [!WARNING]
> Claude Code does not read Codex's skill directory. Install the same skills
> separately under `~/.claude/skills`; placing them only under `~/.codex/skills`
> will leave them unavailable in Claude Code.

```sh
cd ~/projects/ICAIRE/icaire-workbench
mkdir -p ~/.claude/skills

for skill_dir in skills/*; do
  test -f "$skill_dir/SKILL.md" || continue
  skill_name="$(basename "$skill_dir")"
  target="$HOME/.claude/skills/$skill_name"
  rm -rf "$target"
  cp -R "$skill_dir" "$target"
  printf 'Installed %s\n' "$skill_name"
done
```

Verify:

```sh
test -f ~/.claude/skills/icaire-team-onboarding/SKILL.md
test -f ~/.claude/skills/icaire-whats-next/SKILL.md
test -f ~/.claude/skills/icaire-check-update/SKILL.md
```

## 6. Add the ICAIRE Cortex MCP server

### Codex (recommended)

Let Codex own registration, authentication, and verification:

```sh
codex mcp add icaire \
  --url https://icaire-cortex-server-production.up.railway.app/mcp
codex mcp login icaire
codex mcp get icaire
codex mcp list
```

Open the resulting OAuth page for the user, let them approve access, then
return to Codex and confirm the server is enabled. Start a fresh Codex session
after authentication so the full tool surface is available.

### Claude Code (alternative; manual)

> [!WARNING]
> Claude Code cannot install its own MCP servers from the agent session. The
> user must manually run the following commands, then use Claude Code's `/mcp`
> menu to finish authentication. This is an extra setup step that is not
> required in the recommended Codex flow.

```sh
claude mcp add --transport http --scope user icaire \
  https://icaire-cortex-server-production.up.railway.app/mcp
claude mcp get icaire
claude mcp list
```

Open the `/mcp` menu in Claude Code, select `icaire`, and start authentication.
Open the resulting OAuth link for the user. If the browser does not open
automatically, clearly provide the link and any one-time code shown by the
flow. After approval, start a fresh Claude Code session and rerun
`claude mcp get icaire` and `claude mcp list`.

## 7. Verify ICAIRE access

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
active ICAIRE member, stop and ask the ICAIRE brain administrator to create or
activate that member record.

## 8. Run team onboarding

After MCP verification succeeds, run the installed
`icaire-team-onboarding` skill for the authenticated member. Use the member's
answers to recommend the most relevant role-specific skills from `README.md`.

The installation is complete only when:

- the session is confirmed to be Codex or Claude Code, not a normal Claude
  chat;
- Windows users have working Git for Windows and GitHub CLI, plus Git Bash when
  using Claude Code;
- GitHub device OAuth and private-repository access are verified;
- the ICAIRE and Everyday Skills packs are installed in the selected runtime's
  correct skills directory;
- the selected runtime shows the `icaire` MCP server;
- ICAIRE MCP OAuth is complete;
- the harmless MCP read checks succeed in a fresh session; and
- team onboarding has run for an active ICAIRE member.
