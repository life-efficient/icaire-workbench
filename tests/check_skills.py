#!/usr/bin/env python3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
AUTOMATIONS = ROOT / "automations"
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
    for line in frontmatter.strip().splitlines():
        if ": " not in line:
            raise ValueError(f"bad frontmatter line: {line!r}")
        key, value = line.split(": ", 1)
        keys.append(key)
        values[key] = value
    return keys, values


def main() -> int:
    errors: list[str] = []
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

        if keys != ["name", "description"]:
            errors.append(
                f"{skill_file.relative_to(ROOT)}: frontmatter keys must be name, description"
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
        elif f"${skill_dir.name}" not in agent_file.read_text():
            errors.append(
                f"{agent_file.relative_to(ROOT)}: default prompt must include ${skill_dir.name}"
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

    if errors:
        print("\n".join(errors))
        return 1

    print(
        f"ok: {len(skill_files)} skills and {len(automation_files)} automations validated"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
