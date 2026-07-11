from pathlib import Path
import re
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "icaire-educate-create-social-motion-graphic"
SKILL = SKILL_DIR / "SKILL.md"
AGENT = SKILL_DIR / "agents" / "openai.yaml"


class SocialMotionGraphicSkillTest(unittest.TestCase):
    def setUp(self):
        self.text = SKILL.read_text(encoding="utf-8")

    def test_frontmatter_and_folder_name(self):
        match = re.match(r"---\n(.*?)\n---", self.text, re.DOTALL)
        self.assertIsNotNone(match)
        frontmatter = yaml.safe_load(match.group(1))
        self.assertEqual(set(frontmatter), {"name", "description"})
        self.assertEqual(frontmatter["name"], SKILL_DIR.name)

    def test_skillify_contract_sections_and_step_antipatterns(self):
        for heading in ("## Contract Checklist", "## Workflow", "## Anti-Patterns", "## Output"):
            self.assertIn(heading, self.text)
        workflow = self.text.split("## Workflow", 1)[1].split("## Anti-Patterns", 1)[0]
        steps = re.findall(r"^\d+\. ", workflow, re.MULTILINE)
        self.assertGreaterEqual(len(steps), 6)
        self.assertEqual(workflow.count("Anti-patterns:"), len(steps))

    def test_motion_hierarchy_is_explicit(self):
        for phrase in (
            "Keep still and always visible",
            "May reveal or move",
            "title, logos, CTA, and complete QR remain visible",
            "background movement is obvious at normal playback size",
            "Adding background graphics but leaving them static",
        ):
            self.assertIn(phrase, self.text)

    def test_agent_metadata_routes_to_skill(self):
        metadata = yaml.safe_load(AGENT.read_text(encoding="utf-8"))["interface"]
        self.assertIn("$icaire-educate-create-social-motion-graphic", metadata["default_prompt"])
        self.assertIn("animated backgrounds", metadata["short_description"])


if __name__ == "__main__":
    unittest.main()
