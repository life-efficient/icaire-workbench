#!/usr/bin/env python3
import importlib.util
import base64
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "icaire-reportify" / "scripts" / "render_report_pdf.py"
ASSETS = ROOT / "assets" / "brand"


SAMPLE_REPORT = {
    "title": "ICAIRE Internal Status Report",
    "audience": "Internal leadership",
    "period": "June 17-18, 2026",
    "classification": "Internal",
    "prepared_for": "ICAIRE leadership",
    "prepared_by": "ICAIRE",
    "executive_summary": [
        "ICAIRE is operating a 21-initiative portfolio with GFEAI 2026 as the main delivery anchor.",
        "The current leadership need is stronger KPI alignment, dependency tracking, and reporting cadence."
    ],
    "highlights": [
        {"label": "Portfolio", "value": "21 initiatives"},
        {"label": "Pillars", "value": "5"},
        {"label": "Anchor", "value": "GFEAI 2026"},
        {"label": "Status", "value": "Source-limited"}
    ],
    "sections": [
        {
            "title": "Confirmed Updates",
            "items": [
                {
                    "heading": "Reporting",
                    "body": "Reports need to support internal leadership and external UNESCO/SDAIA audiences.",
                    "status": "confirmed"
                },
                {
                    "heading": "RAM 2.0",
                    "body": "Arabic translation depends on receiving the latest UNESCO Doha draft.",
                    "status": "confirmed"
                }
            ]
        }
    ],
    "risks": [
        {
            "title": "KPI alignment",
            "severity": "high",
            "body": "Several initiatives still have TBD, unclear, or inconsistent strategic KPIs."
        }
    ],
    "decisions_needed": [
        "Confirm the reporting cadence and format with Dr. Majid.",
        "Assign an owner for dependency tracking."
    ],
    "missing_information": [
        "Confirmed initiative-by-initiative status.",
        "Confirmed partner commitments and support allocation."
    ],
    "assumptions": [
        "This report is based on retrieved ICAIRE context and is not a final leadership submission."
    ],
    "sources": [
        "Remote ICAIRE: ops/icaire-portfolio-overview.md",
        "Remote ICAIRE: meetings/reem-alruways-icaire-2026-06-18-bba2ff17.md"
    ],
}

ONE_PIXEL_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
)


@unittest.skipIf(importlib.util.find_spec("reportlab") is None, "reportlab is not installed")
class ReportifyPdfTest(unittest.TestCase):
    def load_renderer(self):
        spec = importlib.util.spec_from_file_location("render_report_pdf", SCRIPT)
        self.assertIsNotNone(spec)
        assert spec is not None
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)
        return module

    def test_brand_assets_are_optional_untracked_inputs(self) -> None:
        expected = [
            ASSETS / "report" / "icaire-lockup.png",
            ASSETS / "report" / "unesco-lockup.png",
        ]
        for path in expected:
            with self.subTest(path=path):
                self.assertFalse(path.exists())

    def test_renderer_uses_icaire_brand_green(self) -> None:
        module = self.load_renderer()

        self.assertEqual(module.BRAND_GREEN.hexval().lower(), "0x4a9549")

    def test_renderer_uses_repo_brand_lockups(self) -> None:
        module = self.load_renderer()

        self.assertEqual(module.ICAIRE_LOCKUP, ASSETS / "report" / "icaire-lockup.png")
        self.assertEqual(module.UNESCO_LOCKUP, ASSETS / "report" / "unesco-lockup.png")
        self.assertIsNone(module.brand_lockup_table())

    def test_renderer_creates_pdf(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            input_path = tmp_path / "report.json"
            output_path = tmp_path / "report.pdf"
            input_path.write_text(json.dumps(SAMPLE_REPORT), encoding="utf-8")

            subprocess.run(
                [sys.executable, str(SCRIPT), str(input_path), str(output_path)],
                check=True,
                cwd=ROOT,
            )

            self.assertTrue(output_path.exists())
            self.assertTrue(output_path.read_bytes().startswith(b"%PDF-"))
            self.assertGreater(output_path.stat().st_size, 2_500)

    def test_renderer_places_relative_figure_in_ordered_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            image_path = tmp_path / "result.png"
            image_path.write_bytes(ONE_PIXEL_PNG)
            input_path = tmp_path / "report.json"
            output_path = tmp_path / "report.pdf"
            input_path.write_text(
                json.dumps(
                    {
                        "schema_version": 2,
                        "archetype": "analysis",
                        "title": "Evidence-led analysis",
                        "audience": "Internal leadership",
                        "period": "July 2026",
                        "blocks": [
                            {"type": "heading", "text": "Finding"},
                            {"type": "paragraph", "text": "The figure belongs next to this finding."},
                            {
                                "type": "figure",
                                "path": "result.png",
                                "caption": "Figure 1. Inline evidence.",
                                "width_mm": 80,
                            },
                            {
                                "type": "callout",
                                "tone": "teal",
                                "heading": "Interpretation",
                                "body": "Archetypes guide the story but do not force fixed sections.",
                            },
                        ],
                    }
                ),
                encoding="utf-8",
            )

            subprocess.run(
                [sys.executable, str(SCRIPT), str(input_path), str(output_path)],
                check=True,
                cwd=ROOT,
            )

            self.assertTrue(output_path.exists())
            self.assertTrue(output_path.read_bytes().startswith(b"%PDF-"))
            self.assertGreater(output_path.stat().st_size, 2_500)

    def test_missing_figure_fails_clearly(self) -> None:
        module = self.load_renderer()

        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(FileNotFoundError, "Figure image does not exist"):
                module.build_story(
                    {
                        "title": "Missing figure",
                        "blocks": [{"type": "figure", "path": "missing.png"}],
                    },
                    base_dir=Path(tmp),
                )


if __name__ == "__main__":
    unittest.main()
