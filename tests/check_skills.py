#!/usr/bin/env python3
import argparse
import os
import re
from filecmp import cmp
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
AUTOMATIONS = ROOT / "automations"
README = ROOT / "README.md"
DEFAULT_AUTOMATIONS = {
    "icaire-check-update",
    "icaire-prepare-standup",
    "icaire-ingest-granola",
    "icaire-share-updates",
    "sync-board-and-brain",
}
AUTOMATION_RRULES = {
    "icaire-share-updates": "FREQ=DAILY;BYHOUR=8;BYMINUTE=0;BYSECOND=0",
    "icaire-ingest-granola": "FREQ=DAILY;BYHOUR=8;BYMINUTE=10;BYSECOND=0",
    "sync-board-and-brain": "FREQ=DAILY;BYHOUR=8;BYMINUTE=20;BYSECOND=0",
    "icaire-prepare-standup": "FREQ=DAILY;BYHOUR=8;BYMINUTE=30;BYSECOND=0",
    "icaire-check-update": "FREQ=DAILY;BYHOUR=8;BYMINUTE=50;BYSECOND=0",
}


def parse_selected_skill_names() -> tuple[set[str], set[str]]:
    selected_role_sections = {
        part.strip()
        for part in os.environ.get("ICAIRE_ROLE_SECTIONS", "").split(",")
        if part.strip()
    }

    lines = README.read_text().splitlines()
    general_skills: list[str] = []
    role_sections: dict[str, list[str]] = {}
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
        raise ValueError(
            "Unknown ICAIRE_ROLE_SECTIONS value(s): "
            + ", ".join(sorted(unknown_sections))
            + f"\nAvailable role sections from README.md: {available}"
        )

    selected_skills = set(general_skills)
    for section in selected_role_sections:
        selected_skills.update(role_sections[section])

    if not general_skills:
        raise ValueError("No general-purpose skills found in README.md")
    if not selected_skills:
        raise ValueError("No ICAIRE skills selected for installation")

    return selected_skills, selected_role_sections


def parse_frontmatter(path: Path) -> tuple[list[str], dict[str, str]]:
    text = path.read_text()
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter")
    try:
        _, frontmatter, _ = text.split("---\n", 2)
    except ValueError as exc:
        raise ValueError("malformed frontmatter") from exc

    keys: list[str] = []
    values: dict[str, str] = {}
    lines = frontmatter.strip().splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith((" ", "-")):
            index += 1
            continue
        if ":" not in line:
            raise ValueError(f"bad frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        value = value.lstrip()
        keys.append(key)

        if value == "|":
            block_lines: list[str] = []
            index += 1
            while index < len(lines) and (
                lines[index].startswith(" ") or not lines[index].strip()
            ):
                block_lines.append(lines[index].strip())
                index += 1
            values[key] = " ".join(part for part in block_lines if part)
            continue

        values[key] = value.strip("\"'")
        index += 1
    return keys, values


def validate_repo(errors: list[str]) -> tuple[int, int]:
    skill_files = sorted(SKILLS.glob("*/SKILL.md"))
    if not skill_files:
        errors.append("no skills found under skills/*/SKILL.md")

    for skill_file in skill_files:
        skill_dir = skill_file.parent
        try:
            keys, values = parse_frontmatter(skill_file)
        except ValueError as exc:
            errors.append(f"{skill_file.relative_to(ROOT)}: {exc}")
            continue

        allowed_keys = {"name", "version", "description", "triggers", "tools", "mutating"}
        unknown_keys = sorted(set(keys) - allowed_keys)
        if unknown_keys:
            errors.append(
                f"{skill_file.relative_to(ROOT)}: unknown frontmatter keys: "
                + ", ".join(unknown_keys)
            )
        if "name" not in keys or "description" not in keys:
            errors.append(
                f"{skill_file.relative_to(ROOT)}: frontmatter must include name and description"
            )
        if values.get("name") != skill_dir.name:
            errors.append(
                f"{skill_file.relative_to(ROOT)}: name must match folder name"
            )
        if "Use when" not in values.get("description", ""):
            errors.append(
                f"{skill_file.relative_to(ROOT)}: description must include Use when"
            )

        agent_file = skill_dir / "agents" / "openai.yaml"
        if not agent_file.exists():
            errors.append(f"{agent_file.relative_to(ROOT)}: missing")
        else:
            agent_text = agent_file.read_text()
            display_name_match = re.search(
                r'^\s*display_name:\s*"([^"]+)"\s*$',
                agent_text,
                re.MULTILINE,
            )
            display_name = display_name_match.group(1) if display_name_match else None
            if f"${skill_dir.name}" not in agent_text and (
                not display_name or display_name not in agent_text
            ):
                errors.append(
                    f"{agent_file.relative_to(ROOT)}: default prompt must include "
                    f"${skill_dir.name} or its display_name"
                )

    automation_files = sorted(AUTOMATIONS.glob("*/automation.toml"))
    automation_ids = {path.parent.name for path in automation_files}
    missing_automations = DEFAULT_AUTOMATIONS - automation_ids
    if missing_automations:
        errors.append(
            "missing default automations: " + ", ".join(sorted(missing_automations))
        )

    for automation_file in automation_files:
        text = automation_file.read_text()
        automation_id = automation_file.parent.name
        if f'id = "{automation_id}"' not in text:
            errors.append(
                f"{automation_file.relative_to(ROOT)}: id must match folder name"
            )
        if 'kind = "cron"' not in text:
            errors.append(f"{automation_file.relative_to(ROOT)}: kind must be cron")
        if "FREQ=DAILY" not in text:
            errors.append(f"{automation_file.relative_to(ROOT)}: must run daily")
        if "BYHOUR=8" not in text:
            errors.append(f"{automation_file.relative_to(ROOT)}: must run in the morning")
        expected_rrule = AUTOMATION_RRULES.get(automation_id)
        if expected_rrule and f'rrule = "{expected_rrule}"' not in text:
            errors.append(
                f"{automation_file.relative_to(ROOT)}: expected rrule {expected_rrule}"
            )

    return len(skill_files), len(automation_files)


def validate_active_install(errors: list[str]) -> tuple[int, int, Path]:
    codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    target_skills = codex_home / "skills"
    target_automations = codex_home / "automations"

    try:
        selected_skills, _selected_role_sections = parse_selected_skill_names()
    except ValueError as exc:
        errors.append(str(exc))
        return 0, 0, codex_home

    repo_skill_names = {
        path.parent.name
        for path in SKILLS.glob("*/SKILL.md")
    }
    missing_repo_skills = sorted(selected_skills - repo_skill_names)
    if missing_repo_skills:
        errors.append(
            "README.md lists missing skill directories: "
            + ", ".join(missing_repo_skills)
        )

    active_skill_count = 0
    for skill_name in sorted(selected_skills):
        installed_dir = target_skills / skill_name
        installed_file = installed_dir / "SKILL.md"
        expected_dir = SKILLS / skill_name
        expected_file = expected_dir / "SKILL.md"

        if not installed_file.exists():
            errors.append(f"active install missing selected skill: {installed_file}")
            continue
        active_skill_count += 1

        if not installed_dir.is_symlink():
            errors.append(
                f"active install skill is not a symlink: {installed_dir}"
            )
            continue

        resolved_dir = installed_dir.resolve()
        if resolved_dir != expected_dir:
            errors.append(
                "active install skill points outside this checkout: "
                f"{installed_dir} -> {resolved_dir}; expected {expected_dir}"
            )
            continue

        if installed_file.resolve() != expected_file:
            errors.append(
                "active install skill file resolves incorrectly: "
                f"{installed_file} -> {installed_file.resolve()}; "
                f"expected {expected_file}"
            )

    active_automation_count = 0
    for automation_file in sorted(AUTOMATIONS.glob("*/automation.toml")):
        automation_id = automation_file.parent.name
        installed_file = target_automations / automation_id / "automation.toml"

        if not installed_file.exists():
            errors.append(f"active install missing automation: {installed_file}")
            continue
        active_automation_count += 1

        if not cmp(automation_file, installed_file, shallow=False):
            errors.append(
                "active install automation differs from packaged template: "
                f"{installed_file}; refresh from {automation_file}"
            )

    return active_skill_count, active_automation_count, codex_home


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--active-install",
        action="store_true",
        help=(
            "also verify selected ICAIRE skills and packaged automations are "
            "installed in ${CODEX_HOME:-~/.codex}"
        ),
    )
    args = parser.parse_args()

    errors: list[str] = []
    skill_count, automation_count = validate_repo(errors)

    active_skill_count = 0
    active_automation_count = 0
    codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    if args.active_install:
        active_skill_count, active_automation_count, codex_home = validate_active_install(
            errors
        )

    if errors:
        print("\n".join(errors))
        return 1

    message = f"ok: {skill_count} skills and {automation_count} automations validated"
    if args.active_install:
        message += (
            f"; active install at {codex_home} has {active_skill_count} selected "
            f"skills and {active_automation_count} automations"
        )
    print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
