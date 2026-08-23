import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text()


class WrapperContractTest(unittest.TestCase):
    def test_wrapper_contract_is_explicit(self):
        self.assertIn("check-for-public-facing-achievements", SKILL)
        self.assertIn("icaire-social-content-planning", SKILL)
        self.assertIn("do not draft copy", SKILL.lower())
        self.assertIn("Production Handoff", SKILL)


if __name__ == "__main__":
    unittest.main()
