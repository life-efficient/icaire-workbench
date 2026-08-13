from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text()
EXPERIMENT = (ROOT / "references" / "experiment-record.md").read_text()
YAML = (ROOT / "agents" / "openai.yaml").read_text()


class OptimizationContractTest(unittest.TestCase):
    def test_structure(self):
        self.assertTrue(SKILL.startswith("---\nname: icaire-content-optimization\n"))
        for heading in ("## Contract Checklist", "## Workflow", "## Anti-Patterns", "## Output"):
            self.assertIn(heading, SKILL)
        self.assertGreaterEqual(SKILL.count("Anti-patterns:"), 6)

    def test_protocol_and_report_contract(self):
        self.assertIn("protocols/icaire-content-optimization-interpretation", SKILL)
        self.assertIn("exactly two main sections: `Analysis` and `Optimization`", SKILL)
        self.assertIn("Do not draft final posts, publish, message, or modify account state", SKILL)

    def test_experiment_is_pre_registered(self):
        for phrase in ("source finding identifier", "comparison or baseline", "decision rule", "next review date"):
            self.assertIn(phrase, EXPERIMENT)
        self.assertIn("Do not change the hypothesis", EXPERIMENT)

    def test_agent_metadata(self):
        self.assertIn("$icaire-content-optimization", YAML)


if __name__ == "__main__":
    unittest.main()
