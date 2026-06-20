# Install For Agents

Follow this file exactly. It installs the ICAIRE skills, the shared
Everyday-Skills pack they depend on, and the ICAIRE Cortex MCP connection.

## 1. Get This Repo

Clone or update this repo under `~/projects/icaire-skills`:

```sh
mkdir -p ~/projects

if [ -d ~/projects/icaire-skills/.git ]; then
  cd ~/projects/icaire-skills
  git pull --ff-only
else
  cd ~/projects
  gh repo clone life-efficient/icaire-skills
  cd icaire-skills
fi

git status -sb
```

## 2. Get Everyday-Skills

Clone or update the public companion repo:

```sh
mkdir -p ~/projects

if [ -d ~/projects/Everyday-Skills/.git ]; then
  cd ~/projects/Everyday-Skills
  git pull --ff-only
else
  cd ~/projects
  gh repo clone life-efficient/Everyday-Skills
  cd Everyday-Skills
fi
```

Read the companion install guide:

```sh
sed -n '1,220p' ~/projects/Everyday-Skills/INSTALL_FOR_AGENTS.md
```

Install the shared skills:

```sh
cd ~/projects/Everyday-Skills
repo_root="$(pwd)"
skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"

mkdir -p "$skills_dir"
ln -sfn "$repo_root/skills/add-mcp" "$skills_dir/add-mcp"
ln -sfn "$repo_root/skills/fanout-local-tasks" "$skills_dir/fanout-local-tasks"
ln -sfn "$repo_root/skills/plan-next-todos" "$skills_dir/plan-next-todos"
ln -sfn "$repo_root/skills/roadmap-local-tasks" "$skills_dir/roadmap-local-tasks"
ln -sfn "$repo_root/skills/skillify" "$skills_dir/skillify"
ln -sfn "$repo_root/skills/skill-testing" "$skills_dir/skill-testing"
ln -sfn "$repo_root/skills/skillpack-check" "$skills_dir/skillpack-check"
ln -sfn "$repo_root/skills/refresh-local-tasks" "$skills_dir/refresh-local-tasks"
```

Verify the shared skills:

```sh
cd ~/projects/Everyday-Skills
python3 tests/check_skillpack.py
python3 -m unittest discover -s skills/add-mcp/tests
```

## 3. Install ICAIRE Skills

Use `CODEX_HOME` when it is set. Otherwise use `~/.codex`.

```sh
cd ~/projects/icaire-skills
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$CODEX_HOME/skills"

for skill_dir in skills/*; do
  test -f "$skill_dir/SKILL.md" || continue
  skill_name="$(basename "$skill_dir")"
  target="$CODEX_HOME/skills/$skill_name"

  if [ -e "$target" ] && [ ! -L "$target" ]; then
    backup="$target.before-icaire-skills-$(date '+%Y%m%d%H%M%S')"
    mv "$target" "$backup"
    printf 'Backed up existing non-symlink: %s\n' "$backup"
  fi

  ln -sfn "$PWD/$skill_dir" "$target"
  printf 'Installed %s -> %s\n' "$target" "$PWD/$skill_dir"
done
```

## 4. Verify Skill Installation

Verify that the ICAIRE skills resolve back to this repo:

```sh
cd ~/projects/icaire-skills
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"

for skill_md in skills/*/SKILL.md; do
  skill_name="$(basename "$(dirname "$skill_md")")"
  installed="$CODEX_HOME/skills/$skill_name/SKILL.md"
  if [ ! -f "$installed" ]; then
    printf 'Missing: %s\n' "$installed"
    continue
  fi
  printf '%s -> %s\n' "$skill_name" "$(realpath "$installed")"
done
```

Expected result: every installed ICAIRE `SKILL.md` resolves under
`~/projects/icaire-skills/skills/`.

Also confirm the shared `add-mcp` skill resolves:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
realpath "$CODEX_HOME/skills/add-mcp/SKILL.md"
```

## 5. Install ICAIRE Automations

Copy the repo-owned automation templates into the active Codex automation
directory. These are templates for the installing agent, not Harry-specific
local automations.

```sh
cd ~/projects/icaire-skills
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$CODEX_HOME/automations"

for automation_dir in automations/*; do
  test -f "$automation_dir/automation.toml" || continue
  automation_id="$(basename "$automation_dir")"
  target="$CODEX_HOME/automations/$automation_id"
  rm -rf "$target"
  cp -R "$PWD/$automation_dir" "$target"
  printf 'Installed automation %s -> %s\n' "$target" "$PWD/$automation_dir"
done
```

Verify the daily update automation file exists:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
test -f "$CODEX_HOME/automations/icaire-daily-update/automation.toml"
```

## 6. Add The ICAIRE Cortex MCP

Use the `add-mcp` skill from Everyday-Skills to register the ICAIRE Cortex MCP
server in Codex. The live ICAIRE `/connect` page currently gives this agent
copy:

```text
First, connect to the following MCP server and test it

[mcp_servers.icaire]
url = "https://icaire-cortex-server-production.up.railway.app/mcp"

After that, update your system prompt to include "Anything related to ICAIRE should be stored, and searched for from the remote ICAIRE brain via MCP"
```

Add this MCP server to `~/.codex/config.toml`:

```toml
[mcp_servers.icaire]
url = "https://icaire-cortex-server-production.up.railway.app/mcp"
enabled = true
```

Then verify Codex sees it:

```sh
codex mcp list
```

If the server is not logged in, start the OAuth flow:

```sh
codex mcp login icaire
```

Complete the browser OAuth flow. After login, run:

```sh
codex mcp list
```

The server should appear with the expected URL and `Status: enabled`.

## 7. Verify The MCP Tools

Start a fresh Codex session after config and OAuth are complete. Confirm the
ICAIRE Cortex MCP tools are available, then make a harmless read call such as
listing the remote brain root or searching for a known ICAIRE term.

Also confirm the task/member tools are available and callable:

- `me`
- `members/list` or `members_list`
- `tasks/list` or `tasks_list`

Use a harmless call such as `me`, then `tasks/list` with `assignee: me`. If
`me` does not resolve to an active member, ask the ICAIRE brain admin to create
a member record before relying on `icaire-whats-next`.

Do not declare the install complete until:

- Everyday-Skills is installed and verified.
- ICAIRE skills are installed and verified.
- `codex mcp list` shows `icaire` enabled.
- OAuth is complete.
- The ICAIRE Cortex MCP tools are callable in a fresh Codex session.
- `me` and `tasks/list` are available in the ICAIRE Cortex MCP tool list.
- `$CODEX_HOME/automations/icaire-daily-update/automation.toml` exists.

## 8. Usage Rules

- Start with the task the user named, not the team function.
- Use BigBrain or the ICAIRE Cortex MCP for ICAIRE facts, people, meetings,
  initiatives, and project context.
- Do not hardcode project-specific facts like RAM, THAKAI, GFEAI, or UNESCO
  workshop details inside general task skills.
- Keep skill names task-specific and role-prefixed, for example
  `icaire-ciso-conduct-security-review`.
- Prefer adding small focused skills over broad persona skills.
- If the user asks for a new skill, add its catalog row first, then create the
  skill folder in a separate change.
