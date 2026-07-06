# Install For Agents

Follow this file exactly. It installs the ICAIRE skills, delegates shared
skill installation to Everyday-Skills, and connects the ICAIRE Cortex MCP.

## Contract

Success looks like this:

- The agent owns the setup end to end and handles the technical steps.
- The relevant ICAIRE skills are installed locally and Codex can find them.
- The user does not have to deal with technical setup details. The only
  user-visible setup steps should be browser OAuth pages when authentication is
  needed.
- The user can access the ICAIRE brain over MCP from Codex.
- The overall experience feels smooth, guided, and non-technical.

## 1. Confirm GitHub Access

This repository is private. Before doing any ICAIRE workbench setup, confirm
the user is authenticated with GitHub in Codex and that Codex can access
`life-efficient/icaire-workbench` through the GitHub connector.

The installing agent must also confirm the local machine is authenticated with
the GitHub CLI, because the GitHub connector may not cover every clone, fetch,
or pull path needed during install and later updates.

If the GitHub connector is not available in Codex, handle the setup in the
Codex UI for the user:

1. Open Plugins for the user in the Codex UI.
2. Search for `GitHub`.
3. Add the GitHub connector.
4. Authenticate it.
5. Restart Codex.

If the user says they already added and authenticated GitHub but the connector
still does not appear, have them restart Codex before continuing.

Then the agent should verify GitHub CLI authentication and private-repo access.
Preferred flow:

```sh
gh auth status
gh auth setup-git
git ls-remote https://github.com/life-efficient/icaire-workbench.git >/dev/null
```

If `gh auth status` shows the machine is not authenticated, the agent should
start the browser-based GitHub OAuth flow and open the auth page for the user:

```sh
gh auth login --web --git-protocol https
gh auth setup-git
git ls-remote https://github.com/life-efficient/icaire-workbench.git >/dev/null
```

If `gh auth status` is already authenticated but `git ls-remote` still fails,
the agent should run:

```sh
gh auth setup-git
git ls-remote https://github.com/life-efficient/icaire-workbench.git >/dev/null
```

Keep the interaction non-technical. The only user-visible remediation step
should be the browser OAuth flow if it is needed. When an auth page is
required, open it for the user instead of telling them what URL to visit. Do
not ask the user to manually configure Git credentials unless the GitHub CLI
browser flow fails.

Do not continue to repo-specific steps until both of these are true:

- The GitHub connector is available in Codex and authenticated.
- The local machine is authenticated with the GitHub CLI.
- Private-repo access to `life-efficient/icaire-workbench` succeeds.

## 2. Get This Repo

Clone or update this repo under `~/projects/ICAIRE/icaire-workbench`. If an older
checkout exists at `~/projects/icaire-skills` or `~/projects/ICAIRE/icaire-skills`,
rename it to the new path before continuing so the local checkout matches the
GitHub repository name.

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

## 3. Get Everyday-Skills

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

Read and follow the companion install guide. Do not duplicate the
Everyday-Skills skill list here; that repo owns its own install surface and may
add or remove required skills over time.

```sh
sed -n '1,220p' ~/projects/Everyday-Skills/INSTALL_FOR_AGENTS.md
```

After following that guide, verify the shared skills from the Everyday-Skills
repo:

```sh
cd ~/projects/Everyday-Skills
python3 tests/check_skillpack.py
python3 -m unittest discover -s skills/add-mcp/tests
```

## 4. Install General ICAIRE Skills

Use `README.md` as the source of truth for the skill catalog. Do not duplicate
the department list or skill list in this install guide.

Install ICAIRE skills in two passes, but do the role-specific pass later after
MCP verification and team onboarding:

1. Read the `README.md` Skill Catalog.
2. First run the installer with `ICAIRE_ROLE_SECTIONS` empty. This installs
   every skill listed under `General Purpose Skills`, including
   `icaire-team-onboarding`.
3. Do not ask a separate sector or role-specific skill question yet. The
   onboarding skill will collect role, reporting, background, and first-task
   context after MCP verification.
4. After onboarding, return to this same installer with `ICAIRE_ROLE_SECTIONS`
   set to the selected README subsection headings. This keeps the
   general-purpose skills installed and adds only the selected role-specific
   skills.

Set `ICAIRE_ROLE_SECTIONS` to a comma-separated list of exact role-specific
subsection headings chosen from the README for the second pass. Leave it empty
for the first pass, or when the user explicitly wants general-purpose skills
only.

Use `CODEX_HOME` when it is set. Otherwise use `~/.codex`.

```sh
cd ~/projects/ICAIRE/icaire-workbench
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
ICAIRE_ROLE_SECTIONS="${ICAIRE_ROLE_SECTIONS:-}"

python3 - <<'PY'
import os
import re
import shutil
from pathlib import Path

repo = Path.cwd()
readme = repo / "README.md"
skills_root = repo / "skills"
codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
target_root = codex_home / "skills"
target_root.mkdir(parents=True, exist_ok=True)

selected_role_sections = {
    part.strip()
    for part in os.environ.get("ICAIRE_ROLE_SECTIONS", "").split(",")
    if part.strip()
}

lines = readme.read_text().splitlines()
general_skills = []
role_sections = {}
mode = None
current_role = None

for line in lines:
    if line == "### General Purpose Skills":
        mode = "general"
        current_role = None
        continue
    if line == "### Role Specific Skills":
        mode = "role"
        current_role = None
        continue
    if line.startswith("### ") and line not in {
        "### General Purpose Skills",
        "### Role Specific Skills",
    }:
        mode = None
        current_role = None
        continue
    if mode == "role" and line.startswith("#### "):
        current_role = line.removeprefix("#### ").strip()
        role_sections.setdefault(current_role, [])
        continue

    match = re.match(r"^\| `([^`]+)` \|", line)
    if not match:
        continue
    skill_name = match.group(1)
    if mode == "general":
        general_skills.append(skill_name)
    elif mode == "role" and current_role:
        role_sections[current_role].append(skill_name)

unknown_sections = selected_role_sections - set(role_sections)
if unknown_sections:
    available = ", ".join(sorted(role_sections))
    raise SystemExit(
        "Unknown ICAIRE_ROLE_SECTIONS value(s): "
        + ", ".join(sorted(unknown_sections))
        + f"\nAvailable role sections from README.md: {available}"
    )

selected_skills = set(general_skills)
for section in selected_role_sections:
    selected_skills.update(role_sections[section])

if not general_skills:
    raise SystemExit("No general-purpose skills found in README.md")
if not selected_skills:
    raise SystemExit("No ICAIRE skills selected for installation")

repo_skill_names = {
    path.parent.name
    for path in skills_root.glob("*/SKILL.md")
}
missing = sorted(selected_skills - repo_skill_names)
if missing:
    raise SystemExit("README.md lists missing skill directories: " + ", ".join(missing))

for skill_name in sorted(selected_skills):
    source = skills_root / skill_name
    target = target_root / skill_name

    if target.exists() or target.is_symlink():
        if target.is_symlink() and target.resolve().is_relative_to(repo):
            target.unlink()
        elif not target.is_symlink():
            backup = target.with_name(
                target.name + ".before-icaire-workbench-" + __import__("datetime").datetime.now().strftime("%Y%m%d%H%M%S")
            )
            shutil.move(str(target), str(backup))
            print(f"Backed up existing non-symlink: {backup}")
        else:
            target.unlink()

    target.symlink_to(source)
    print(f"Installed {target} -> {source}")

for skill_name in sorted(repo_skill_names - selected_skills):
    target = target_root / skill_name
    if target.is_symlink() and target.resolve().is_relative_to(repo):
        target.unlink()
        print(f"Removed unselected ICAIRE skill symlink: {target}")

print()
print("Installed general-purpose skills:")
for skill_name in sorted(general_skills):
    print(f"- {skill_name}")

if selected_role_sections:
    print("Installed role-specific sections:")
    for section in sorted(selected_role_sections):
        print(f"- {section}")
else:
    print("Installed role-specific sections: none")
PY
```

## 5. Verify Skill Installation

Verify that the selected ICAIRE skills resolve back to this repo and that no
unselected ICAIRE skill symlinks remain from an earlier broader install:

```sh
cd ~/projects/ICAIRE/icaire-workbench
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
ICAIRE_ROLE_SECTIONS="${ICAIRE_ROLE_SECTIONS:-}"

python3 - <<'PY'
import os
import re
from pathlib import Path

repo = Path.cwd()
readme = repo / "README.md"
skills_root = repo / "skills"
codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
target_root = codex_home / "skills"
selected_role_sections = {
    part.strip()
    for part in os.environ.get("ICAIRE_ROLE_SECTIONS", "").split(",")
    if part.strip()
}

lines = readme.read_text().splitlines()
general_skills = []
role_sections = {}
mode = None
current_role = None

for line in lines:
    if line == "### General Purpose Skills":
        mode = "general"
        current_role = None
        continue
    if line == "### Role Specific Skills":
        mode = "role"
        current_role = None
        continue
    if line.startswith("### ") and line not in {
        "### General Purpose Skills",
        "### Role Specific Skills",
    }:
        mode = None
        current_role = None
        continue
    if mode == "role" and line.startswith("#### "):
        current_role = line.removeprefix("#### ").strip()
        role_sections.setdefault(current_role, [])
        continue
    match = re.match(r"^\| `([^`]+)` \|", line)
    if not match:
        continue
    if mode == "general":
        general_skills.append(match.group(1))
    elif mode == "role" and current_role:
        role_sections[current_role].append(match.group(1))

selected_skills = set(general_skills)
for section in selected_role_sections:
    selected_skills.update(role_sections.get(section, []))

repo_skill_names = {
    path.parent.name
    for path in skills_root.glob("*/SKILL.md")
}

errors = []
for skill_name in sorted(selected_skills):
    installed = target_root / skill_name / "SKILL.md"
    if not installed.exists():
        errors.append(f"Missing selected skill: {installed}")
        continue
    resolved = installed.resolve()
    print(f"{skill_name} -> {resolved}")
    if not str(resolved).startswith(str(repo / "skills")):
        errors.append(f"Selected skill does not resolve to this repo: {skill_name} -> {resolved}")

for skill_name in sorted(repo_skill_names - selected_skills):
    installed_dir = target_root / skill_name
    if installed_dir.is_symlink() and installed_dir.resolve().is_relative_to(repo):
        errors.append(f"Unselected ICAIRE skill is still symlinked: {installed_dir}")

if errors:
    raise SystemExit("\n".join(errors))
PY
```

Expected result: every selected ICAIRE `SKILL.md` resolves under
`~/projects/ICAIRE/icaire-workbench/skills/`, and no unselected ICAIRE skill
symlink from this repo remains installed.

Also confirm the shared `add-mcp` skill resolves:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
realpath "$CODEX_HOME/skills/add-mcp/SKILL.md"
```

## 6. Install ICAIRE Automations

Copy the repo-owned automation templates into the active Codex automation
directory. These are templates for the installing agent, not Harry-specific
local automations.

The default ICAIRE automation package contains five morning automations. They
run in dependency order so recent ICAIRE chat context reaches the brain before
later jobs read from it:

- `icaire-share-updates`: runs at 08:00 and uses `icaire-provide-update` to
  publish recent ICAIRE-relevant updates from the member's chats into the
  brain.
- `icaire-ingest-granola`: runs at 08:10 and uses the member's Granola MCP
  connection to ingest recent ICAIRE meeting transcripts, checking the brain for
  duplicate uploads before writing.
- `sync-board-and-brain`: runs at 08:20 and uses the matching skill to review
  and reconcile
  ICAIRE Board initiatives/tasks with the remote brain from Board state, brain
  tasks, and recent ICAIRE-relevant Codex threads.
- `icaire-prepare-standup`: runs at 08:30 and prepares the member's progress,
  blockers, and next steps from recent chats and the ICAIRE brain.
- `icaire-check-update`: runs at 08:50 and uses the `$icaire-check-update`
  skill contract to check for upstream or release updates, preserve teammate
  skill customizations, apply changelog agent instructions, refresh installed
  ICAIRE skills and automations, and verify the repo.

```sh
cd ~/projects/ICAIRE/icaire-workbench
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

Verify the five default automation files exist in the active Codex automation
root:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
for automation_id in \
  icaire-share-updates \
  icaire-ingest-granola \
  sync-board-and-brain \
  icaire-prepare-standup \
  icaire-check-update
do
  test -f "$CODEX_HOME/automations/$automation_id/automation.toml"
done
```

Then run the active-install validator. This checks that selected ICAIRE skills
resolve from the active Codex skills root back into this checkout, and that
packaged automation files under the active Codex automation root match the
templates in this repo:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
python3 tests/check_skills.py --active-install
```

The `icaire-share-updates` automation must apply an ICAIRE relevance and
sensitivity filter before writing to the brain:

- Skip clearly unrelated personal material, including personal bank statements,
  private personal notes, non-ICAIRE family/admin updates, private commercial
  work, client work, and unrelated personal or business context.
- Do not copy skipped personal material into the final report; report skipped
  categories only.
- Normal ICAIRE operating context is allowed when relevant and permitted by the
  filing rules, including names, work emails, meeting attendees, partner
  details, institutional relationships, and contact context.

Confirm the installed automation contains this filter:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
grep -q "filter out material that is clearly unrelated to ICAIRE" \
  "$CODEX_HOME/automations/icaire-share-updates/automation.toml"
```

Confirm the Granola ingestion automation requires duplicate checks before
writing:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
grep -q "check for duplicates before writing" \
  "$CODEX_HOME/automations/icaire-ingest-granola/automation.toml"
```

The installing agent must also verify that the user's Granola MCP connector is
available before declaring `icaire-ingest-granola` ready. If Granola is not
connected in the user's agent runtime, install the automation but report that
the Granola connector still needs to be connected before the automation can
ingest transcripts.

Confirm the update-check automation delegates to the skill contract instead of
duplicating the release/update process:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
grep -q "icaire-check-update skill contract" \
  "$CODEX_HOME/automations/icaire-check-update/automation.toml"
grep -q '\$icaire-check-update' \
  "$CODEX_HOME/automations/icaire-check-update/automation.toml"
```

Confirm the Board/brain sync automation is review-first and requires the Board
snapshot tool:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
grep -q "review-then-apply" \
  "$CODEX_HOME/automations/sync-board-and-brain/automation.toml"
grep -q "board_snapshot" \
  "$CODEX_HOME/automations/sync-board-and-brain/automation.toml"
```

## 7. Add The ICAIRE Cortex MCP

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

Open the resulting browser auth page for the user so they can complete the
OAuth flow there without extra navigation steps. After login, run:

```sh
codex mcp list
```

The server should appear with the expected URL and `Status: enabled`.

## 8. Verify The MCP Tools

Start a fresh Codex session after config and OAuth are complete. Confirm the
ICAIRE Cortex MCP tools are available, then make a harmless read call such as
listing the remote brain root or searching for a known ICAIRE term.

Codex may expose MCP tools lazily. A partial tool-discovery result is not proof
that the remote ICAIRE brain failed to serve the missing tools. Before
diagnosing the remote brain as unhealthy, force targeted discovery for the full
ICAIRE tool surface and then verify a harmless call.

The full contribution surface expected from ICAIRE Cortex is:

- `me`
- `members/list` or `members_list`
- `tasks/list` or `tasks_list`
- `tasks/create` or `tasks_create`
- `tasks/update` or `tasks_update`
- `search`
- `query`
- `list`
- `read`
- `filing_rules`
- `list_raw_files`
- `read_raw_file`
- `create_page`
- `create_raw_file`
- `create_raw_file_with_page`
- `update_raw_file`
- `delete_raw_file`
- `update_page`

Use harmless calls such as `me`, `read` on `index.md`, `query` for a known
ICAIRE topic such as `GFEAI 2026`, and `tasks/list` with `assignee: me`. If
`me` does not resolve to an active member, ask the ICAIRE brain admin to create
a member record before relying on `icaire-whats-next`.

If `codex mcp list` shows `icaire` enabled but a fresh session only exposes a
subset of the tools above, run targeted tool discovery for names such as
`mcp__icaire read query create_page update_page me tasks/create`. Do not report
the remote brain as missing those tools until targeted discovery and a harmless
live call both fail.

## 9. Run Team Onboarding And Install Role-Specific Skills

After ICAIRE Cortex MCP verification succeeds, use the `icaire-team-onboarding`
skill for the newly configured team member. Do this before selecting
role-specific skills so the install flow does not ask duplicate sector or role
questions.

Use this prompt in the same agent thread:

```text
Use $icaire-team-onboarding to onboard me now that ICAIRE workbench installation and ICAIRE Cortex MCP verification are complete.
```

The onboarding skill must start with `me`; do not continue if the authenticated
member cannot be resolved. When onboarding completes, use the member's role,
reporting line, background, workstreams, and first-task answers to choose the
best matching role-specific subsection headings from `README.md`.

If the role match is ambiguous, show the user the exact role-specific subsection
headings from `README.md` and ask which ones to install. Then run the installer
from section 4 again with `ICAIRE_ROLE_SECTIONS` set to the selected exact
headings, and rerun the verification from section 5.

Do not declare the install complete until:

- The user only had to interact with browser OAuth pages when authentication
  was needed.
- The setup experience stayed non-technical and agent-led.
- Everyday-Skills is installed and verified.
- General-purpose ICAIRE skills are installed and verified.
- `icaire-team-onboarding` has run after ICAIRE Cortex MCP verification for the
  authenticated active member.
- Role-specific ICAIRE skills are installed only after onboarding, using the
  member's answers to select the relevant `README.md` role sections.
- Codex can find the installed ICAIRE skills locally.
- `codex mcp list` shows `icaire` enabled.
- OAuth is complete.
- The ICAIRE Cortex MCP tools are callable in a fresh Codex session.
- `me`, `read`, `query`, `list`, `search`, `filing_rules`, `tasks/list`,
  `tasks/create`, and `tasks/update` are available in the ICAIRE Cortex MCP
  tool list after targeted discovery.
- The Granola MCP connector is available, or the installer clearly reports that
  `icaire-ingest-granola` is installed but not ready.
- `$CODEX_HOME/automations/icaire-share-updates/automation.toml` exists.
- `$CODEX_HOME/automations/icaire-ingest-granola/automation.toml` exists.
- `$CODEX_HOME/automations/sync-board-and-brain/automation.toml` exists.
- `$CODEX_HOME/automations/icaire-prepare-standup/automation.toml` exists.
- `$CODEX_HOME/automations/icaire-check-update/automation.toml` exists.
- `python3 tests/check_skills.py --active-install` passes, proving the active
  Codex skills and automations resolve from the correct local roots.
