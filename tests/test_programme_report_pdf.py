#!/usr/bin/env python3
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "icaire-programme-lead-prepare-report" / "scripts" / "render_programme_report_pdf.py"
ASSETS = ROOT / "assets" / "brand"


SAMPLE_REPORT = {
    "title": "ICAIRE Internal Programme Status Report",
    "audience": "Internal leadership",
    "period": "June 17-18, 2026",
    "classification": "Internal",
    "prepared_for": "ICAIRE leadership",
    "prepared_by": "ICAIRE Programme Lead",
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
                    "heading": "Programme reporting",
                    "body": "Reporting needs to support internal leadership and external UNESCO/SDAIA audiences.",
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
        "Assign a programme-management owner for dependency tracking."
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


@unittest.skipIf(importlib.util.find_spec("reportlab") is None, "reportlab is not installed")
class ProgrammeReportPdfTest(unittest.TestCase):
    def load_renderer(self):
        spec = importlib.util.spec_from_file_location("render_programme_report_pdf", SCRIPT)
        self.assertIsNotNone(spec)
        assert spec is not None
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)
        return module

    def test_brand_assets_exist(self) -> None:
        expected = [
            ASSETS / "original" / "icaire-lockup-original.png",
            ASSETS / "original" / "unesco-lockup-original.png",
            ASSETS / "report" / "icaire-lockup.png",
            ASSETS / "report" / "unesco-lockup.png",
        ]
        for path in expected:
            with self.subTest(path=path):
                self.assertTrue(path.exists())
                self.assertGreater(path.stat().st_size, 10_000)

    def test_renderer_uses_icaire_brand_green(self) -> None:
        module = self.load_renderer()

        self.assertEqual(module.BRAND_GREEN.hexval().lower(), "0x4a9549")

    def test_renderer_uses_repo_brand_lockups(self) -> None:
        module = self.load_renderer()

        self.assertEqual(module.ICAIRE_LOCKUP, ASSETS / "report" / "icaire-lockup.png")
        self.assertEqual(module.UNESCO_LOCKUP, ASSETS / "report" / "unesco-lockup.png")
        self.assertIsNotNone(module.brand_lockup_table())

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
            self.assertGreater(output_path.stat().st_size, 10_000)


if __name__ == "__main__":
    unittest.main()
