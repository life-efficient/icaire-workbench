#!/usr/bin/env python3
"""Install the ICAIRE skills selected from the README catalog."""

from __future__ import annotations

import argparse
import os
import re
import shutil
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SKILLS = ROOT / "skills"


def parse_catalog() -> tuple[list[str], dict[str, list[str]]]:
    general_skills: list[str] = []
    role_sections: dict[str, list[str]] = {}
    mode = None
    current_role = None

    for line in README.read_text(encoding="utf-8").splitlines():
        if line == "### General Purpose Skills":
            mode = "general"
            current_role = None
            continue
        if line == "### Role Specific Skills":
            mode = "role"
            current_role = None
            continue
        if line.startswith("### "):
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

    if not general_skills:
        raise ValueError("No general-purpose skills found in README.md")
    return general_skills, role_sections


def target_root(runtime: str, explicit_target: Path | None) -> Path:
    if explicit_target is not None:
        return explicit_target.expanduser()
    if runtime == "claude":
        return Path.home() / ".claude" / "skills"
    codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    return codex_home / "skills"


def backup_existing(target: Path) -> Path | None:
    if not target.exists() and not target.is_symlink():
        return None
    if target.is_symlink():
        target.unlink()
        return None

    stamp = datetime.now().strftime("%Y%m%d%H%M%S")
    backup = target.with_name(f"{target.name}.before-icaire-skills-{stamp}")
    suffix = 1
    while backup.exists():
        backup = target.with_name(
            f"{target.name}.before-icaire-skills-{stamp}-{suffix}"
        )
        suffix += 1
    shutil.move(str(target), str(backup))
    return backup


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install general and explicitly selected ICAIRE skills."
    )
    parser.add_argument(
        "--runtime",
        choices=("codex", "claude"),
        default="codex",
        help="Agent runtime whose skills directory should receive the links.",
    )
    parser.add_argument(
        "--role-section",
        action="append",
        default=[],
        help="Exact README role heading to install; may be repeated.",
    )
    parser.add_argument(
        "--target-root",
        type=Path,
        help=argparse.SUPPRESS,
    )
    args = parser.parse_args()

    general_skills, role_sections = parse_catalog()
    selected_sections = {
        section.strip()
        for section in [
            *args.role_section,
            *os.environ.get("ICAIRE_ROLE_SECTIONS", "").split(","),
        ]
        if section.strip()
    }
    unknown_sections = selected_sections - set(role_sections)
    if unknown_sections:
        available = ", ".join(sorted(role_sections))
        raise SystemExit(
            "Unknown ICAIRE role section(s): "
            + ", ".join(sorted(unknown_sections))
            + f"\nAvailable sections from README.md: {available}"
        )

    selected_skills = set(general_skills)
    for section in selected_sections:
        selected_skills.update(role_sections[section])

    repo_skill_names = {
        path.parent.name for path in SKILLS.glob("*/SKILL.md")
    }
    missing = sorted(selected_skills - repo_skill_names)
    if missing:
        raise SystemExit(
            "README.md lists missing skill directories: " + ", ".join(missing)
        )

    destination = target_root(args.runtime, args.target_root)
    destination.mkdir(parents=True, exist_ok=True)

    for skill_name in sorted(selected_skills):
        source = SKILLS / skill_name
        target = destination / skill_name
        backup = backup_existing(target)
        if backup:
            print(f"Backed up existing non-symlink: {backup}")
        target.symlink_to(source)
        print(f"Installed {target} -> {source}")

    print()
    print("Installed general-purpose skills:")
    for skill_name in sorted(general_skills):
        print(f"- {skill_name}")
    print("Installed role-specific sections:")
    if selected_sections:
        for section in sorted(selected_sections):
            print(f"- {section}")
    else:
        print("- none")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
