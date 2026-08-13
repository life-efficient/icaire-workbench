from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text()
SCHEMA = (ROOT / "references" / "post-level-schema.md").read_text()
YAML = (ROOT / "agents" / "openai.yaml").read_text()


class CollectionContractTest(unittest.TestCase):
    def test_frontmatter_and_sections(self):
        self.assertRegex(SKILL, r"\A---\nname: icaire-audience-data-collection\ndescription: [^\n]+\n---")
        for heading in ("## Contract Checklist", "## Workflow", "## Anti-Patterns", "## Output"):
            self.assertIn(heading, SKILL)

    def test_history_and_scope_guards(self):
        for phrase in ("Never overwrite", "raw-data/runs/<run-id>/", "Repeated post keys across runs are expected", "no social account state was changed"):
            self.assertIn(phrase, SKILL)
        self.assertGreaterEqual(SKILL.count("Anti-patterns:"), 6)

    def test_schema_is_observation_level(self):
        for field in ("post_key", "collection_run_id", "post_id", "publication_timestamp", "extraction_timestamp", "visual_presence", "raw_record_hash"):
            self.assertIn(f"`{field}`", SCHEMA)
        self.assertIn("`snapshot_key`: `post_key:extraction_timestamp`", SCHEMA)
        self.assertIn("missing or hidden counter is not zero", SCHEMA)

    def test_agent_metadata(self):
        self.assertIn("$icaire-audience-data-collection", YAML)


if __name__ == "__main__":
    unittest.main()
