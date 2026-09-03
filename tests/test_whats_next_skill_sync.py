#!/usr/bin/env python3
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ICAIRE_SKILL = ROOT / "skills" / "icaire-whats-next" / "SKILL.md"
ICAIRE_AGENT = ROOT / "skills" / "icaire-whats-next" / "agents" / "openai.yaml"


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


class WhatsNextSkillContractTest(unittest.TestCase):
    def test_icaire_whats_next_has_remote_task_classification_semantics(self) -> None:
        icaire = ICAIRE_SKILL.read_text(encoding="utf-8")
        for snippet in SHARED_SKILL_SEMANTICS:
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, icaire)

    def test_icaire_agent_prompt_has_remote_task_classification_semantics(self) -> None:
        icaire = ICAIRE_AGENT.read_text(encoding="utf-8")
        for snippet in SHARED_AGENT_SEMANTICS:
            with self.subTest(snippet=snippet):
                self.assertIn(snippet, icaire)


if __name__ == "__main__":
    unittest.main()
