import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class InstallGuideTests(unittest.TestCase):
    def test_public_install_surfaces_recommend_codex_and_support_claude_code(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()
        readme = (ROOT / "README.md").read_text()

        self.assertIn("Codex is the recommended, first-class setup", install_guide)
        self.assertIn("Codex (recommended) or Claude Code", readme)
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

    def test_codex_mcp_flow_is_first_class(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertIn("codex mcp add icaire", install_guide)
        self.assertIn("codex mcp login icaire", install_guide)
        self.assertIn("codex mcp list", install_guide)

    def test_claude_code_caveats_are_prominent_and_specific(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertGreaterEqual(install_guide.count("> [!WARNING]"), 3)
        self.assertIn("Claude Code cannot install its own MCP servers", install_guide)
        self.assertIn("~/.claude/skills", install_guide)
        self.assertIn("${CODEX_HOME:-~/.codex}/skills", install_guide)
        self.assertIn("claude mcp add --transport http --scope user icaire", install_guide)
        self.assertIn("Open the `/mcp` menu in Claude Code", install_guide)


if __name__ == "__main__":
    unittest.main()
