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

    def test_setup_agent_tooling_is_not_an_icaire_member_requirement(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertIn("setup-agent operations", install_guide)
        self.assertIn("member does not install or operate", install_guide)
        self.assertIn("GitHub CLI", install_guide)
        self.assertIn("not a dependency that ICAIRE teammates need to manage", install_guide)

    def test_missing_setup_tools_are_installed_without_a_confirmation_pause(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertIn("install missing", install_guide)
        self.assertIn("without asking the teammate whether it", install_guide)
        self.assertIn("winget install --id GitHub.cli", install_guide)
        self.assertIn("brew install gh", install_guide)
        self.assertIn("sudo apt-get install -y git gh", install_guide)
        self.assertIn("Do not stop", install_guide)
        self.assertIn("routine install confirmation", install_guide)

    def test_codex_mcp_flow_is_first_class(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertIn("## 5. Add the ICAIRE Cortex MCP server (setup agent/operator only)", install_guide)
        self.assertIn("operator instructions, not member instructions", install_guide)
        self.assertIn("codex mcp add icaire", install_guide)
        self.assertIn("codex mcp login icaire", install_guide)
        self.assertIn("codex mcp list", install_guide)
        self.assertIn("only setup action is to", install_guide)

    def test_remote_brain_setup_does_not_require_bigbrain_cli(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertIn("ICAIRE Cortex is a hosted remote brain", install_guide)
        self.assertIn("the BigBrain CLI", install_guide)
        self.assertIn("Everyday-Skills is an optional companion pack", install_guide)
        self.assertIn("scripts/install_icaire_skills.py", install_guide)
        self.assertIn("Do not install, configure, or invoke a BigBrain CLI", install_guide)
        self.assertNotIn('rm -rf "$target"', install_guide)

    def test_remote_dashboard_is_the_member_surface_without_local_explorer(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()
        readme = (ROOT / "README.md").read_text()
        dashboard = (ROOT / "skills" / "icaire-dashboard" / "SKILL.md").read_text()
        onboarding = (ROOT / "skills" / "icaire-team-onboarding" / "SKILL.md").read_text()

        self.assertIn("## 8. Open the authenticated remote dashboard", install_guide)
        self.assertIn("remote ICAIRE dashboard is the member-facing browser surface", install_guide)
        self.assertIn("Local filesystem and file-registry Explorer features are", install_guide)
        self.assertIn("The authenticated remote dashboard is the member-facing browser surface", readme)
        self.assertIn("file-registry Explorer features", dashboard)
        self.assertIn("local filesystem or file-registry Explorer features", onboarding)

    def test_role_specific_install_is_catalog_driven_and_confirmed(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()
        onboarding = (ROOT / "skills" / "icaire-team-onboarding" / "SKILL.md").read_text()

        self.assertIn("`README.md` as the catalog source of truth", install_guide)
        self.assertIn("explicit confirmation", install_guide)
        self.assertIn("icaire-skill-catalog", onboarding)
        self.assertIn("explicit confirmation", onboarding)

    def test_claude_code_caveats_are_prominent_and_specific(self):
        install_guide = (ROOT / "INSTALL_FOR_AGENTS.md").read_text()

        self.assertGreaterEqual(install_guide.count("> [!WARNING]"), 3)
        self.assertIn("Claude Code cannot install its own MCP servers", install_guide)
        self.assertIn("~/.claude/skills", install_guide)
        self.assertIn("${CODEX_HOME:-~/.codex}/skills", install_guide)
        self.assertIn("claude mcp add --transport http --scope user icaire", install_guide)
        self.assertIn("Open the `/mcp` menu in Claude Code", install_guide)
        self.assertIn("manual operator path", install_guide)
        self.assertIn("commands remain operator-only", install_guide)


if __name__ == "__main__":
    unittest.main()
