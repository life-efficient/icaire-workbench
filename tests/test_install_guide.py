import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class InstallGuideTests(unittest.TestCase):
    def test_public_install_surfaces_are_claude_code_specific(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()
        readme = (ROOT / "README.md").read_text()

        self.assertNotIn("Codex", install_guide)
        self.assertNotIn("Codex", readme)
        self.assertNotIn("/Claude Code", install_guide)
        self.assertNotIn("/Claude Code", readme)
        self.assertIn("claude --version", install_guide)
        self.assertIn("Do not continue from a normal Claude chat", install_guide)

    def test_windows_flow_installs_and_authenticates_required_tools(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertIn("winget install --id Git.Git", install_guide)
        self.assertIn("winget install --id GitHub.cli", install_guide)
        self.assertIn("CLAUDE_CODE_GIT_BASH_PATH", install_guide)
        self.assertIn("gh auth login", install_guide)
        self.assertIn("--web --clipboard", install_guide)
        self.assertIn("one-time device code", install_guide)

    def test_claude_code_mcp_flow_is_present(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertIn("claude mcp add --transport http --scope user icaire", install_guide)
        self.assertIn("Open the `/mcp` menu in Claude Code", install_guide)
        self.assertIn("claude mcp list", install_guide)


if __name__ == "__main__":
    unittest.main()
