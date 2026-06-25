---
name: icaire-skill-catalog
description: Show the ICAIRE workbench catalog from README.md and install additional role-specific skills from this repo. Use when the user asks what ICAIRE skills exist, wants to see the skills catalog, wants to add more ICAIRE skills later, or wants role-specific skill recommendations.
---

# ICAIRE Skill Catalog

Show the ICAIRE skill catalog and install additional skills from this repo after
the initial general-purpose install.

## Contract

- Treat `README.md` in the ICAIRE workbench repo as the source of truth for the
  catalog.
- Do not maintain a separate hardcoded list of departments or skills in this
  skill.
- General-purpose skills should already be installed by
  `INSTALL_FOR_AGENTS.md`; use this skill to inspect the catalog and add
  role-specific skills later.
- Ask before installing or removing skill symlinks.
- Use `CODEX_HOME` when it is set. Otherwise use `~/.codex`.

## Workflow

1. Locate the ICAIRE workbench repo:
   - Prefer `~/projects/ICAIRE/icaire-workbench` when it exists.
   - Otherwise use `~/projects/ICAIRE/icaire-skills` when present and rename it
     to `~/projects/ICAIRE/icaire-workbench`.
   - Otherwise use `~/projects/icaire-skills` when present and rename it to
     `~/projects/ICAIRE/icaire-workbench`.
   - If neither exists, ask the user for the repo path or tell them to run
     `INSTALL_FOR_AGENTS.md` first.
2. Read the repo `README.md`.
3. Parse the `Skill Catalog` section:
   - `### General Purpose Skills`
   - `### Role Specific Skills`
   - nested `####` function sections
   - table rows whose first column is a backticked skill name
4. If the user only wants to see the catalog, summarize it by section and show
   the skill names with short purpose text from the README table.
5. If the user wants recommendations, ask what they do at ICAIRE and what
   workflows they expect Codex to help with. Match their answer to the
   role-specific function headings from the README.
6. Before installation, show:
   - general-purpose skills already expected to be installed
   - selected role-specific function headings
   - skill names that will be added
7. After explicit confirmation, symlink the selected skill directories into
   `$CODEX_HOME/skills`.
8. Verify every selected installed `SKILL.md` resolves under the ICAIRE workbench
   repo.

## Install Command

Use this pattern after the user confirms the role-specific sections to install:

```sh
cd ~/projects/ICAIRE/icaire-workbench
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
ICAIRE_ROLE_SECTIONS="Comms / Content,Research / Policy"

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
role_sections = {}
mode = None
current_role = None

for line in lines:
    if line == "### Role Specific Skills":
        mode = "role"
        current_role = None
        continue
    if line.startswith("### ") and line != "### Role Specific Skills":
        mode = None
        current_role = None
        continue
    if mode == "role" and line.startswith("#### "):
        current_role = line.removeprefix("#### ").strip()
        role_sections.setdefault(current_role, [])
        continue
    match = re.match(r"^\| `([^`]+)` \|", line)
    if match and mode == "role" and current_role:
        role_sections[current_role].append(match.group(1))

unknown_sections = selected_role_sections - set(role_sections)
if unknown_sections:
    available = ", ".join(sorted(role_sections))
    raise SystemExit(
        "Unknown ICAIRE_ROLE_SECTIONS value(s): "
        + ", ".join(sorted(unknown_sections))
        + f"\nAvailable role sections from README.md: {available}"
    )

selected_skills = set()
for section in selected_role_sections:
    selected_skills.update(role_sections[section])

if not selected_skills:
    raise SystemExit("No role-specific skills selected")

for skill_name in sorted(selected_skills):
    source = skills_root / skill_name
    target = target_root / skill_name
    if not (source / "SKILL.md").exists():
        raise SystemExit(f"Missing skill directory: {source}")

    if target.exists() or target.is_symlink():
        if target.is_symlink():
            target.unlink()
        else:
            backup = target.with_name(
                target.name
                + ".before-icaire-skill-catalog-"
                + __import__("datetime").datetime.now().strftime("%Y%m%d%H%M%S")
            )
            shutil.move(str(target), str(backup))
            print(f"Backed up existing non-symlink: {backup}")

    target.symlink_to(source)
    print(f"Installed {target} -> {source}")
PY
```

Replace `ICAIRE_ROLE_SECTIONS` with exact `####` headings from the README.

## Output Requirements

- When showing the catalog, group skills under the same headings as the README.
- When recommending installs, explain which README headings matched the user's
  role and why.
- When installing, report installed skill names and verification results.
- If no role-specific skills match, ask the user to choose from the README
  headings instead of guessing.

## Guardrails

- Do not invent skills that are not listed in `README.md`.
- Do not install all role-specific skills by default.
- Do not edit skill files during catalog or installation work.
- Do not remove non-ICAIRE skills from `$CODEX_HOME/skills`.
