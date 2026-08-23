import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "package_social_content_batch.py"


class SocialContentBatchPackagingTest(unittest.TestCase):
    def test_packages_required_files_without_hidden_metadata(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            batch = root / "2026-W34"
            batch.mkdir()
            (batch / "README.md").write_text("review")
            (batch / "batch.xlsx").write_bytes(b"xlsx")
            (batch / "review.pdf").write_bytes(b"pdf")
            (batch / "visual.png").write_bytes(b"png")
            (batch / ".DS_Store").write_bytes(b"ignored")
            output = root / "review.zip"

            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(batch), "--output", str(output)],
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            with zipfile.ZipFile(output) as archive:
                names = archive.namelist()
            self.assertEqual(
                names,
                [
                    "2026-W34/README.md",
                    "2026-W34/batch.xlsx",
                    "2026-W34/review.pdf",
                    "2026-W34/visual.png",
                ],
            )


if __name__ == "__main__":
    unittest.main()
