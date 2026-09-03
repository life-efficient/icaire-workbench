import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts" / "install_icaire_skills.py"


class InstallIcaireSkillsTests(unittest.TestCase):
    def run_installer(self, *args: str) -> Path:
        target_root = Path(tempfile.mkdtemp()) / "skills"
        result = subprocess.run(
            [sys.executable, str(INSTALLER), "--target-root", str(target_root), *args],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("Installed general-purpose skills:", result.stdout)
        return target_root

    def test_general_install_uses_catalog_and_skips_role_specific_skills(self):
        target_root = self.run_installer()

        self.assertTrue((target_root / "icaire-team-onboarding" / "SKILL.md").is_file())
        self.assertFalse(
            (target_root / "icaire-chief-of-staff-prepare-brief").exists()
        )

    def test_role_install_adds_only_the_confirmed_section(self):
        target_root = self.run_installer(
            "--role-section", "Leadership / Programme"
        )

        self.assertTrue(
            (target_root / "icaire-chief-of-staff-prepare-brief" / "SKILL.md").is_file()
        )
        self.assertTrue(
            (target_root / "icaire-programme-lead-track-initiatives" / "SKILL.md").is_file()
        )
        self.assertFalse(
            (target_root / "icaire-ciso-conduct-security-review").exists()
        )


if __name__ == "__main__":
    unittest.main()
