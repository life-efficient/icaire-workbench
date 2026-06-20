#!/usr/bin/env python3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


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

    if errors:
        print("\n".join(errors))
        return 1

    print(f"ok: {len(skill_files)} skills validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
