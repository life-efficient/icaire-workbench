# Install For Agents

This repository contains the ICAIRE skill catalog and any implemented skills under `skills/*/SKILL.md`.

Before installing ICAIRE skills, install the public Everyday-Skills repo so agents also get shared tools such as `/skillify`, `/fanout-tasks`, `/skill-testing`, and `/skillpack-check`.

## 1. Install Everyday-Skills First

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

Follow its agent install guide exactly:

```sh
sed -n '1,220p' INSTALL_FOR_AGENTS.md
```

Then run the install commands from `~/projects/Everyday-Skills/INSTALL_FOR_AGENTS.md`. At minimum, verify that `/skillify` resolves:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
test -f "$CODEX_HOME/skills/skillify/SKILL.md"
realpath "$CODEX_HOME/skills/skillify/SKILL.md"
```

Do not continue with ICAIRE-specific installation until the Everyday-Skills guide has been followed and `/skillify` is available.

## 2. Confirm The ICAIRE Repo

Work from the local checkout:

```sh
cd ~/projects/icaire-skills
git status -sb
```

If the repo is missing, clone it first:

```sh
mkdir -p ~/projects
cd ~/projects
gh repo clone life-efficient/icaire-skills
cd icaire-skills
```

## 3. Inspect The Catalog

Read the README before installing anything:

```sh
sed -n '1,220p' README.md
```

Confirm whether actual skill folders exist:

```sh
find skills -maxdepth 2 -name SKILL.md -print 2>/dev/null | sort
```

If no `SKILL.md` files are present, stop after reading the catalog. Otherwise, continue with installation.

## 4. Locate The Codex Skills Directory

Use `CODEX_HOME` when it is set. Otherwise use `~/.codex`.

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$CODEX_HOME/skills"
printf '%s\n' "$CODEX_HOME/skills"
```

## 5. Install ICAIRE Skills As Symlinks

Install each implemented skill by symlinking its folder into Codex:

```sh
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

## 6. Verify Resolution

Verify every implemented skill resolves to this repo:

```sh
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

Expected result: each installed `SKILL.md` resolves back under `~/projects/icaire-skills/skills/`.

Also re-check that the shared Everyday-Skills install is still available:

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
test -f "$CODEX_HOME/skills/skillify/SKILL.md"
test -f "$CODEX_HOME/skills/fanout-tasks/SKILL.md"
```

## 7. Agent Usage Rules

When using these skills:

- Start with the task the user named, not the team function.
- Use BigBrain or the ICAIRE MCP connector for ICAIRE facts, people, meetings, initiatives, and project context.
- Use `/skillify` from Everyday-Skills when creating or improving skills.
- Do not hardcode project-specific facts like RAM, THAKAI, GFEAI, or UNESCO workshop details inside general task skills.
- Keep skill names task-specific and role-prefixed, for example `icaire-ciso-conduct-security-review`.
- Prefer adding small focused skills over broad persona skills.
- If the user asks for a new skill, add its catalog row first, then create the skill folder in a separate change.

## 8. Current Install Status

Installable skill folders are present when `find skills -maxdepth 2 -name SKILL.md -print` returns one or more files. Install and verify every implemented skill before relying on it in a new agent thread.
