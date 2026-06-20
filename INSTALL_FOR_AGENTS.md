# Install For Agents

This repository currently contains the ICAIRE skill catalog only. The install flow below is written now so future agents have one source of truth once `skills/*/SKILL.md` files are added.

## 1. Confirm The Repo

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

## 2. Inspect The Catalog

Read the README before installing anything:

```sh
sed -n '1,220p' README.md
```

Confirm whether actual skill folders exist:

```sh
find skills -maxdepth 2 -name SKILL.md -print 2>/dev/null | sort
```

If no `SKILL.md` files are present, stop after reading the catalog. The repo has not shipped installable skills yet.

## 3. Locate The Codex Skills Directory

Use `CODEX_HOME` when it is set. Otherwise use `~/.codex`.

```sh
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$CODEX_HOME/skills"
printf '%s\n' "$CODEX_HOME/skills"
```

## 4. Install Skills As Symlinks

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

## 5. Verify Resolution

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

## 6. Agent Usage Rules

When using these skills:

- Start with the task the user named, not the team function.
- Use BigBrain or the ICAIRE MCP connector for ICAIRE facts, people, meetings, initiatives, and project context.
- Do not hardcode project-specific facts like RAM, THAKAI, GFEAI, or UNESCO workshop details inside general task skills.
- Keep skill names task-specific and role-prefixed, for example `icaire-ciso-conduct-security-review`.
- Prefer adding small focused skills over broad persona skills.
- If the user asks for a new skill, add its catalog row first, then create the skill folder in a separate change.

## 7. Current Install Status

As of this catalog commit, there are no installable skill folders yet. Installation becomes meaningful after `skills/<skill-name>/SKILL.md` files are added.
