# Install the ICAIRE Workbench

Follow this file exactly. Own the setup end to end, run the technical steps for
the user, and keep the interaction non-technical. The user should only need to
approve operating-system prompts and complete browser authentication.

## 1. Confirm the runtime

This installer requires **Claude Code**, the terminal-based coding agent. The
Claude website, Claude desktop app, or a normal Claude chat is not sufficient
because this setup needs terminal access, local skills, and MCP configuration.

Before changing the machine, run:

```sh
claude --version
claude doctor
```

Also confirm that the current session can run shell commands and read local
files. If either command is unavailable, stop and help the user install or open
Claude Code. Do not continue from a normal Claude chat.

## 2. Detect the operating system and install prerequisites

Run the appropriate path below. Do not ask the user to install Git or GitHub
CLI manually when the package manager can do it.

### Windows

Claude Code on native Windows requires Git for Windows and uses Git Bash. From
PowerShell, check and install Git for Windows and GitHub CLI:

```powershell
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  winget install --id Git.Git -e --source winget
}

if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
  winget install --id GitHub.cli -e --source winget
}
```

If either package was installed, close and reopen the terminal so `PATH` is
refreshed. Continue in Git Bash, not Command Prompt. If Claude Code cannot find
Git Bash automatically, set its path in PowerShell before restarting it:

```powershell
$env:CLAUDE_CODE_GIT_BASH_PATH="C:\Program Files\Git\bin\bash.exe"
[Environment]::SetEnvironmentVariable(
  "CLAUDE_CODE_GIT_BASH_PATH",
  "C:\Program Files\Git\bin\bash.exe",
  "User"
)
```

In the reopened Git Bash session, verify:

```sh
git --version
gh --version
claude --version
```

If `winget` is unavailable, open the official Git for Windows and GitHub CLI
install pages for the user, let them complete those installers, then reopen Git
Bash and rerun the verification commands. Do not proceed until all three
commands work.

### macOS

```sh
command -v git >/dev/null || xcode-select --install
command -v gh >/dev/null || brew install gh
git --version
gh --version
claude --version
```

### Linux or WSL

Install `git` and `gh` with the system package manager when either is missing,
then verify:

```sh
git --version
gh --version
claude --version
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

Claude Code discovers personal skills under `~/.claude/skills`. Copy the
workbench skills there so the same method works on Windows, macOS, and Linux:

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

Clone or update the public companion skill pack and follow its installer too:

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

Read `~/projects/Everyday-Skills/INSTALL_FOR_AGENTS.md` and apply the Claude
Code path from that guide. Do not silently apply instructions for another
runtime.

Verify the ICAIRE skills:

```sh
test -f ~/.claude/skills/icaire-team-onboarding/SKILL.md
test -f ~/.claude/skills/icaire-whats-next/SKILL.md
test -f ~/.claude/skills/icaire-check-update/SKILL.md
```

## 6. Add the ICAIRE Cortex MCP server

Register the remote server at user scope so it is available in future Claude
Code sessions:

```sh
claude mcp add --transport http --scope user icaire \
  https://icaire-cortex-server-production.up.railway.app/mcp
claude mcp get icaire
claude mcp list
```

Open the `/mcp` menu in Claude Code, select `icaire`, and start authentication.
Open the resulting OAuth link for the user. If the browser does not open
automatically, clearly provide the link and any one-time code shown by the
flow. Let the user approve access, then return to Claude Code and confirm the
server is connected.

Start a fresh Claude Code session after authentication and run:

```sh
claude mcp get icaire
claude mcp list
```

## 7. Verify ICAIRE access

In the fresh session, confirm the ICAIRE MCP tools are available. Make harmless
read calls in this order:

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

- the session is confirmed to be Claude Code, not a normal Claude chat;
- Windows users have working Git for Windows, Git Bash, and GitHub CLI;
- GitHub device OAuth and private-repository access are verified;
- the ICAIRE and Everyday Skills packs are installed;
- `claude mcp list` shows the `icaire` server;
- ICAIRE MCP OAuth is complete in `/mcp`;
- the harmless MCP read checks succeed in a fresh session; and
- team onboarding has run for an active ICAIRE member.
