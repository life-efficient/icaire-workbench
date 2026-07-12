#!/usr/bin/env python3
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BIGBRAIN_ROOT = Path("/Users/hq/projects/bigbrain")
ICAIRE_SKILL = ROOT / "skills" / "icaire-whats-next" / "SKILL.md"
ICAIRE_AGENT = ROOT / "skills" / "icaire-whats-next" / "agents" / "openai.yaml"
BIGBRAIN_SKILL = BIGBRAIN_ROOT / "skills" / "bigbrain-whats-next" / "SKILL.md"
BIGBRAIN_AGENT = BIGBRAIN_ROOT / "skills" / "bigbrain-whats-next" / "agents" / "openai.yaml"


SHARED_SKILL_SEMANTICS = [
    "Call `tasks/list` twice by default, scoped to the authenticated member:",
    "`status: \"in_progress\", assignee: \"me\"`",
    "For a generic request such as \"what's next\"",
    "Omit `assignee` only when the user explicitly asks for all-team",
    "Never issue an unscoped `tasks/list` call by default.",
    "Treat `readiness` and `execution_mode` as useful hints, then read the task",
    "If `## Open Questions` contains substantive questions",
    "unless the task is clearly an interactive guided session whose purpose is to",
    "This section should contain only tasks with `readiness: \"ready\"` and",
    "after the open",
    "questions override above",
    "`I also need your input on a few tasks:`",
    "Do not include input-needed or user-only tasks in the main `What's Next`",
]

SHARED_AGENT_SEMANTICS = [
    "always passing assignee=me by default",
    "Omit the assignee filter only when the user explicitly requests an all-team view",
    "Treat readiness and execution_mode as hints, then read each task body",
    "if Open Questions contains substantive questions",
    "even if frontmatter says ready",
    "unless the task is clearly a guided interactive session meant to resolve those questions",
]


@unittest.skipUnless(BIGBRAIN_SKILL.exists(), "BigBrain repo is not present on this machine")
class WhatsNextSkillSyncTest(unittest.TestCase):
    def test_icaire_whats_next_mirrors_bigbrain_task_classification_semantics(self) -> None:
        bigbrain = normalize_whats_next_skill(BIGBRAIN_SKILL.read_text(encoding="utf-8"))
        icaire = normalize_whats_next_skill(ICAIRE_SKILL.read_text(encoding="utf-8"))

        self.assertEqual(icaire, bigbrain)

        for snippet in SHARED_SKILL_SEMANTICS:
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, bigbrain)
                self.assertIn(snippet, icaire)

    def test_icaire_agent_prompt_mirrors_bigbrain_open_question_override(self) -> None:
        bigbrain = normalized_default_prompt(BIGBRAIN_AGENT.read_text(encoding="utf-8"))
        icaire = normalized_default_prompt(ICAIRE_AGENT.read_text(encoding="utf-8"))

        self.assertEqual(icaire, bigbrain)

        for snippet in SHARED_AGENT_SEMANTICS:
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, bigbrain)
                self.assertIn(snippet, icaire)


def normalize_whats_next_skill(text: str) -> str:
    replacements = {
        'name: "BigBrain: What\'s Next"': "name: icaire-whats-next",
        "BigBrain: What's Next": "ICAIRE: What's Next",
        "BigBrain: Fanout Tasks": "ICAIRE Fanout Tasks",
        "BigBrain Roadmap Tasks": "ICAIRE Roadmap Tasks",
        "BigBrain task pages": "ICAIRE task pages",
        "BigBrain tasks": "ICAIRE tasks",
        "BigBrain MCP": "ICAIRE Cortex MCP",
        "BigBrain `tasks/list`": "ICAIRE `tasks/list`",
        "BigBrain:": "ICAIRE:",
        "BigBrain": "ICAIRE",
        "bigbrain-fanout-tasks": "icaire-fanout-tasks",
        "next BigBrain tasks": "next ICAIRE tasks",
    }
    normalized = text
    for old, new in replacements.items():
        normalized = normalized.replace(old, new)
    return "\n".join(
        line for line in normalized.splitlines()
        if not line.startswith("version:")
        and not line.startswith("triggers:")
        and not line.startswith("tools:")
        and not line.startswith("mutating:")
    )


def normalized_default_prompt(text: str) -> str:
    for line in normalize_whats_next_skill(text).splitlines():
        if line.strip().startswith("default_prompt:"):
            return line.strip()
    raise AssertionError("default_prompt not found")


if __name__ == "__main__":
    unittest.main()
