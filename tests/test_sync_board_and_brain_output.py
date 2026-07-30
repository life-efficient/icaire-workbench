import unittest
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "sync-board-and-brain" / "SKILL.md"
AUTOMATION = ROOT / "automations" / "sync-board-and-brain" / "automation.toml"

EXPECTED_HEADINGS = [
    "Things that I suggest updating in the brain",
    "Things that I suggest updating in the board",
    "Questions",
]

OLD_REVIEW_HEADINGS = [
    "Brain Writes Proposed",
    "Board Writes Proposed",
    "Conflicts",
    "Skipped",
    "Needs Approval",
    "Verification Needed",
    "Conflicts Left Open",
    "Archived Mirrors",
]


class SyncBoardAndBrainOutputTests(unittest.TestCase):
    def test_skill_requires_only_the_three_review_headings(self):
        text = SKILL.read_text()
        output = text.split("## Output", 1)[1].split("## Guardrails", 1)[0]
        template = output.split("```text", 1)[1].split("```", 1)[0]
        headings = re.findall(r"^## (.+)$", template, flags=re.MULTILINE)

        self.assertEqual(headings, EXPECTED_HEADINGS)
        self.assertIn("exactly these three headings", output)
        self.assertIn("bullet points under each and no other headings", output)

        for old_heading in OLD_REVIEW_HEADINGS:
            self.assertNotIn(old_heading, output)

    def test_automation_uses_the_same_simple_review_contract(self):
        text = AUTOMATION.read_text()

        positions = [text.index(heading) for heading in EXPECTED_HEADINGS]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("exactly three headings", text)
        self.assertIn("Put only bullet points under each heading", text)
        self.assertIn("Do not add any other headings", text)

        for old_heading in OLD_REVIEW_HEADINGS:
            self.assertNotIn(old_heading, text)


if __name__ == "__main__":
    unittest.main()
