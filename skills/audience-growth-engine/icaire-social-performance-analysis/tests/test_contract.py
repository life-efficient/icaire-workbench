from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text()
FINDING = (ROOT / "references" / "finding-record.md").read_text()
YAML = (ROOT / "agents" / "openai.yaml").read_text()


class AnalysisContractTest(unittest.TestCase):
    def test_structure(self):
        self.assertTrue(SKILL.startswith("---\nname: icaire-social-performance-analysis\n"))
        for heading in ("## Contract Checklist", "## Workflow", "## Anti-Patterns", "## Output"):
            self.assertIn(heading, SKILL)
        self.assertGreaterEqual(SKILL.count("Anti-patterns:"), 6)

    def test_protocol_and_evidence_gates(self):
        self.assertIn("protocols/icaire-social-performance-analysis", SKILL)
        for phrase in ("Do not claim causation", "observed pattern", "weak signal", "insufficient evidence", "data-quality issue"):
            self.assertIn(phrase.lower(), SKILL.lower())
        self.assertIn("Do not convert patterns into next-week actions here", SKILL)

    def test_finding_traceability(self):
        for phrase in ("sample size", "source run IDs", "counterexamples", "alternative explanations"):
            self.assertIn(phrase, FINDING)

    def test_agent_metadata(self):
        self.assertIn("$icaire-social-performance-analysis", YAML)


if __name__ == "__main__":
    unittest.main()
