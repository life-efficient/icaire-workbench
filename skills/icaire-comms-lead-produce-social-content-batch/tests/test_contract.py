import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text()


class BatchContractTest(unittest.TestCase):
    def test_batch_contract_is_explicit(self):
        self.assertIn("icaire-comms-lead-draft-social-posts", SKILL)
        self.assertIn("social posts/<week>/", SKILL)
        self.assertIn("icaire-social-posts-<week>.xlsx", SKILL)
        self.assertIn("icaire-public-facing-achievements-social-posts-review.pdf", SKILL)
        self.assertIn("scripts/package_social_content_batch.py", SKILL)
        self.assertIn("Do not publish", SKILL)


if __name__ == "__main__":
    unittest.main()
