#!/usr/bin/env python3
"""Render an ICAIRE programme report JSON file as a polished PDF."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Flowable,
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


PAGE_WIDTH, PAGE_HEIGHT = A4
REPO_ROOT = Path(__file__).resolve().parents[3]
ICAIRE_LOCKUP = REPO_ROOT / "assets" / "brand" / "report" / "icaire-lockup.png"
UNESCO_LOCKUP = REPO_ROOT / "assets" / "brand" / "report" / "unesco-lockup.png"
INK = colors.HexColor("#17202A")
MUTED = colors.HexColor("#667085")
LINE = colors.HexColor("#D8DEE8")
BRAND_GREEN = colors.HexColor("#4A9549")
TEAL = colors.HexColor("#1B7F79")
GOLD = colors.HexColor("#B88917")
RED = colors.HexColor("#B42318")
PALE_GREEN = colors.HexColor("#EFF7EE")
PALE_TEAL = colors.HexColor("#EAF7F5")
PALE_GOLD = colors.HexColor("#FFF7E6")
PALE_RED = colors.HexColor("#FEECEC")


class Rule(Flowable):
    def __init__(self, color: colors.Color = LINE, width: float = 1) -> None:
        super().__init__()
        self.color = color
        self.width = width
        self.height = 0

    def wrap(self, avail_width: float, avail_height: float) -> tuple[float, float]:
        self.avail_width = avail_width
        return avail_width, self.width + 2

    def draw(self) -> None:
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.width)
        self.canv.line(0, 0, self.avail_width, 0)


def clean_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")


def as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def para(text: Any, style: ParagraphStyle) -> Paragraph:
    safe = clean_text(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return Paragraph(safe, style)


def build_styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "Title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=24,
            leading=29,
            textColor=INK,
            alignment=TA_LEFT,
            spaceAfter=8,
        ),
        "eyebrow": ParagraphStyle(
            "Eyebrow",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=BRAND_GREEN,
            uppercase=True,
            spaceAfter=6,
        ),
        "meta": ParagraphStyle(
            "Meta",
            parent=base["Normal"],
            fontSize=9,
            leading=12,
            textColor=MUTED,
        ),
        "h2": ParagraphStyle(
            "SectionHeading",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=17,
            textColor=INK,
            spaceBefore=10,
            spaceAfter=6,
        ),
        "h3": ParagraphStyle(
            "ItemHeading",
            parent=base["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=13,
            textColor=INK,
            spaceAfter=2,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13.5,
            textColor=INK,
            spaceAfter=5,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontSize=8,
            leading=10.5,
            textColor=MUTED,
        ),
        "right_small": ParagraphStyle(
            "RightSmall",
            parent=base["BodyText"],
            fontSize=8,
            leading=10.5,
            textColor=MUTED,
            alignment=TA_RIGHT,
        ),
        "chip_label": ParagraphStyle(
            "ChipLabel",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=7,
            leading=9,
            textColor=MUTED,
            alignment=TA_LEFT,
        ),
        "chip_value": ParagraphStyle(
            "ChipValue",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=13,
            textColor=INK,
            alignment=TA_LEFT,
        ),
    }


def bullet_table(items: list[Any], styles: dict[str, ParagraphStyle], accent: colors.Color = BRAND_GREEN) -> Table:
    rows = []
    for item in items:
        if isinstance(item, dict):
            heading = clean_text(item.get("heading") or item.get("title") or "")
            body = clean_text(item.get("body") or item.get("text") or "")
            content = []
            if heading:
                content.append(para(heading, styles["h3"]))
            if body:
                content.append(para(body, styles["body"]))
            if not content:
                content.append(para(json.dumps(item, ensure_ascii=True), styles["body"]))
        else:
            content = [para(item, styles["body"])]
        rows.append([Paragraph("&#8226;", styles["body"]), content])
    table = Table(rows, colWidths=[5 * mm, 158 * mm], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TEXTCOLOR", (0, 0), (0, -1), accent),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return table


def highlight_table(highlights: list[Any], styles: dict[str, ParagraphStyle]) -> Table:
    cells = []
    for item in highlights[:4]:
        if isinstance(item, dict):
            label = item.get("label", "")
            value = item.get("value", "")
        else:
            label = ""
            value = item
        cells.append([para(label, styles["chip_label"]), para(value, styles["chip_value"])])
    while len(cells) < 4:
        cells.append([para("", styles["chip_label"]), para("", styles["chip_value"])])
    table = Table([cells], colWidths=[40 * mm, 40 * mm, 40 * mm, 40 * mm], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE_GREEN),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#B7D9B6")),
                ("INNERGRID", (0, 0), (-1, -1), 0.6, colors.white),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def severity_color(severity: str) -> tuple[colors.Color, colors.Color]:
    key = severity.lower()
    if key in {"critical", "high", "red"}:
        return RED, PALE_RED
    if key in {"medium", "amber", "watch"}:
        return GOLD, PALE_GOLD
    return TEAL, PALE_TEAL


def lockup_image(path: Path, width: float) -> Image | None:
    if not path.exists():
        return None
    flowable = Image(str(path))
    ratio = flowable.imageHeight / flowable.imageWidth
    flowable.drawWidth = width
    flowable.drawHeight = width * ratio
    return flowable


def brand_lockup_table() -> Table | None:
    icaire = lockup_image(ICAIRE_LOCKUP, 72 * mm)
    unesco = lockup_image(UNESCO_LOCKUP, 72 * mm)
    if icaire is None and unesco is None:
        return None

    table = Table([[icaire or "", "", unesco or ""]], colWidths=[75 * mm, 13 * mm, 75 * mm], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return table


def risk_table(risks: list[Any], styles: dict[str, ParagraphStyle]) -> Table:
    rows = []
    for risk in risks:
        if isinstance(risk, dict):
            title = clean_text(risk.get("title", "Risk"))
            severity = clean_text(risk.get("severity", "watch")).upper()
            body = clean_text(risk.get("body", ""))
        else:
            title = "Risk"
            severity = "WATCH"
            body = clean_text(risk)
        accent, background = severity_color(severity)
        badge = Table([[para(severity, styles["chip_label"])]], colWidths=[22 * mm])
        badge.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), background),
                    ("BOX", (0, 0), (-1, -1), 0.5, accent),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                    ("LEFTPADDING", (0, 0), (-1, -1), 5),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        rows.append([badge, [para(title, styles["h3"]), para(body, styles["body"])]])
    table = Table(rows, colWidths=[27 * mm, 136 * mm], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return table


def draw_page(canvas, doc, report: dict[str, Any]) -> None:
    canvas.saveState()
    canvas.setFillColor(BRAND_GREEN)
    canvas.rect(0, 0, 8 * mm, PAGE_HEIGHT, stroke=0, fill=1)
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 18 * mm, PAGE_WIDTH - 18 * mm, 18 * mm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    footer_left = clean_text(report.get("classification", "Internal"))
    footer_right = f"Page {doc.page}"
    canvas.drawString(20 * mm, 12 * mm, footer_left)
    canvas.drawRightString(PAGE_WIDTH - 18 * mm, 12 * mm, footer_right)
    canvas.restoreState()


def add_section(story: list[Any], title: str, items: list[Any], styles: dict[str, ParagraphStyle]) -> None:
    if not items:
        return
    story.append(para(title, styles["h2"]))
    story.append(bullet_table(items, styles))


def build_story(report: dict[str, Any]) -> list[Any]:
    styles = build_styles()
    story: list[Any] = []

    lockups = brand_lockup_table()
    if lockups is not None:
        story.append(lockups)
        story.append(Spacer(1, 5 * mm))

    story.append(para(clean_text(report.get("classification", "Internal")).upper(), styles["eyebrow"]))
    story.append(para(report.get("title", "ICAIRE Programme Report"), styles["title"]))

    meta_bits = [
        ("Audience", report.get("audience")),
        ("Period", report.get("period")),
        ("Prepared for", report.get("prepared_for")),
        ("Prepared by", report.get("prepared_by")),
    ]
    meta_text = " | ".join(f"{label}: {clean_text(value)}" for label, value in meta_bits if value)
    story.append(para(meta_text, styles["meta"]))
    story.append(Spacer(1, 7 * mm))

    highlights = as_list(report.get("highlights"))
    if highlights:
        story.append(highlight_table(highlights, styles))
        story.append(Spacer(1, 6 * mm))

    summary = as_list(report.get("executive_summary"))
    if summary:
        story.append(para("Executive Summary", styles["h2"]))
        for item in summary:
            story.append(para(item, styles["body"]))
        story.append(Rule())

    for section in as_list(report.get("sections")):
        if isinstance(section, dict):
            add_section(story, clean_text(section.get("title", "Updates")), as_list(section.get("items")), styles)

    risks = as_list(report.get("risks"))
    if risks:
        story.append(para("Risks And Blockers", styles["h2"]))
        story.append(risk_table(risks, styles))

    add_section(story, "Leadership Decisions Needed", as_list(report.get("decisions_needed")), styles)
    add_section(story, "Missing Information", as_list(report.get("missing_information")), styles, )
    add_section(story, "Assumptions And Source Limits", as_list(report.get("assumptions")), styles)

    sources = as_list(report.get("sources"))
    if sources:
        story.append(
            KeepTogether(
                [
                    Spacer(1, 3 * mm),
                    Rule(),
                    para("Sources Checked", styles["h2"]),
                    bullet_table(sources, styles, accent=TEAL),
                ]
            )
        )

    return story


def render(report: dict[str, Any], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=22 * mm,
        title=clean_text(report.get("title", "ICAIRE Programme Report")),
        author=clean_text(report.get("prepared_by", "ICAIRE")),
    )
    story = build_story(report)
    doc.build(story, onFirstPage=lambda c, d: draw_page(c, d, report), onLaterPages=lambda c, d: draw_page(c, d, report))


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: render_programme_report_pdf.py report.json report.pdf", file=sys.stderr)
        return 2
    input_path = Path(argv[1])
    output_path = Path(argv[2])
    with input_path.open("r", encoding="utf-8") as handle:
        report = json.load(handle)
    render(report, output_path)
    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
