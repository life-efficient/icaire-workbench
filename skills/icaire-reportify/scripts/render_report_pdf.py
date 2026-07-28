#!/usr/bin/env python3
"""Render an ICAIRE report JSON file as a polished PDF."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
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
        "figure_caption": ParagraphStyle(
            "FigureCaption",
            parent=base["BodyText"],
            fontName="Helvetica-Oblique",
            fontSize=8,
            leading=10.5,
            textColor=MUTED,
            alignment=TA_CENTER,
            spaceBefore=4,
            spaceAfter=8,
        ),
        "callout": ParagraphStyle(
            "Callout",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13.5,
            textColor=INK,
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


def resolve_figure_path(value: Any, base_dir: Path) -> Path:
    path = Path(clean_text(value)).expanduser()
    if not path.is_absolute():
        path = base_dir / path
    path = path.resolve()
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Figure image does not exist: {path}")
    return path


def figure_flowable(block: dict[str, Any], styles: dict[str, ParagraphStyle], base_dir: Path) -> Any:
    path = resolve_figure_path(block.get("path"), base_dir)
    width = min(float(block.get("width_mm", 163)), 163) * mm
    max_height = min(float(block.get("max_height_mm", 205)), 205) * mm
    image = Image(str(path))
    ratio = image.imageHeight / image.imageWidth
    height = width * ratio
    if height > max_height:
        height = max_height
        width = height / ratio
    image.drawWidth = width
    image.drawHeight = height
    image.hAlign = clean_text(block.get("align", "CENTER")).upper()

    items: list[Any] = [image]
    caption = clean_text(block.get("caption"))
    if caption:
        items.append(para(caption, styles["figure_caption"]))
    return KeepTogether(items) if block.get("keep_with_caption", True) else items


def content_table(block: dict[str, Any], styles: dict[str, ParagraphStyle]) -> Table:
    headers = [clean_text(item) for item in as_list(block.get("headers"))]
    raw_rows = as_list(block.get("rows"))
    rows = [[clean_text(cell) for cell in as_list(row)] for row in raw_rows]
    column_count = len(headers) or max((len(row) for row in rows), default=1)
    if headers and len(headers) != column_count:
        raise ValueError("Content table headers and rows must have the same column count.")
    if any(len(row) != column_count for row in rows):
        raise ValueError("Every content table row must have the same column count.")

    widths = as_list(block.get("column_widths_mm"))
    if widths:
        if len(widths) != column_count:
            raise ValueError("column_widths_mm must have one width per table column.")
        col_widths = [float(value) * mm for value in widths]
    else:
        col_widths = [163 * mm / column_count] * column_count

    table_rows: list[list[Any]] = []
    if headers:
        table_rows.append([para(cell, styles["chip_label"]) for cell in headers])
    table_rows.extend([[para(cell, styles["small"]) for cell in row] for row in rows])
    table = Table(table_rows, colWidths=col_widths, hAlign=clean_text(block.get("align", "LEFT")).upper(), repeatRows=1 if headers else 0)
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if headers:
        commands.extend(
            [
                ("BACKGROUND", (0, 0), (-1, 0), PALE_GREEN),
                ("TEXTCOLOR", (0, 0), (-1, 0), INK),
            ]
        )
    table.setStyle(TableStyle(commands))
    return table


def callout_flowable(block: dict[str, Any], styles: dict[str, ParagraphStyle]) -> Table:
    tone = clean_text(block.get("tone", "green")).lower()
    accent, background = {
        "red": (RED, PALE_RED),
        "gold": (GOLD, PALE_GOLD),
        "teal": (TEAL, PALE_TEAL),
        "green": (BRAND_GREEN, PALE_GREEN),
    }.get(tone, (BRAND_GREEN, PALE_GREEN))
    content: list[Any] = []
    if block.get("heading"):
        content.append(para(block.get("heading"), styles["h3"]))
    content.append(para(block.get("body") or block.get("text") or "", styles["callout"]))
    table = Table([[content]], colWidths=[163 * mm], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), background),
                ("BOX", (0, 0), (-1, -1), 0.7, accent),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def add_content_blocks(
    story: list[Any],
    blocks: list[Any],
    styles: dict[str, ParagraphStyle],
    base_dir: Path,
) -> None:
    for raw_block in blocks:
        if not isinstance(raw_block, dict):
            raise ValueError("Every ordered content block must be an object.")
        block_type = clean_text(raw_block.get("type")).lower()
        if raw_block.get("page_break_before"):
            story.append(PageBreak())
        if block_type == "heading":
            level = int(raw_block.get("level", 2))
            story.append(para(raw_block.get("text") or raw_block.get("title") or "", styles["h3" if level >= 3 else "h2"]))
        elif block_type == "paragraph":
            story.append(para(raw_block.get("text") or raw_block.get("body") or "", styles["body"]))
        elif block_type == "bullets":
            story.append(
                bullet_table(
                    as_list(raw_block.get("items")),
                    styles,
                    accent=TEAL if clean_text(raw_block.get("accent")).lower() == "teal" else BRAND_GREEN,
                )
            )
        elif block_type == "figure":
            flowable = figure_flowable(raw_block, styles, base_dir)
            story.extend(flowable if isinstance(flowable, list) else [flowable])
        elif block_type == "table":
            story.append(content_table(raw_block, styles))
            story.append(Spacer(1, 4 * mm))
        elif block_type == "callout":
            story.append(callout_flowable(raw_block, styles))
            story.append(Spacer(1, 4 * mm))
        elif block_type == "rule":
            story.append(Rule())
        elif block_type == "spacer":
            story.append(Spacer(1, float(raw_block.get("height_mm", 4)) * mm))
        elif block_type == "page_break":
            story.append(PageBreak())
        else:
            raise ValueError(f"Unsupported ordered content block type: {block_type or '<missing>'}")


def add_legacy_body(story: list[Any], report: dict[str, Any], styles: dict[str, ParagraphStyle]) -> None:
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
    add_section(story, "Missing Information", as_list(report.get("missing_information")), styles)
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


def build_story(report: dict[str, Any], base_dir: Path | None = None) -> list[Any]:
    styles = build_styles()
    story: list[Any] = []
    resolved_base_dir = (base_dir or Path.cwd()).resolve()

    lockups = brand_lockup_table()
    if lockups is not None:
        story.append(lockups)
        story.append(Spacer(1, 5 * mm))

    story.append(para(clean_text(report.get("classification", "Internal")).upper(), styles["eyebrow"]))
    story.append(para(report.get("title", "ICAIRE Report"), styles["title"]))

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

    ordered_blocks = as_list(report.get("blocks") or report.get("content"))
    if ordered_blocks:
        add_content_blocks(story, ordered_blocks, styles, resolved_base_dir)
    else:
        add_legacy_body(story, report, styles)

    return story


def render(report: dict[str, Any], output_path: Path, base_dir: Path | None = None) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=22 * mm,
        title=clean_text(report.get("title", "ICAIRE Report")),
        author=clean_text(report.get("prepared_by", "ICAIRE")),
    )
    story = build_story(report, base_dir=base_dir)
    doc.build(story, onFirstPage=lambda c, d: draw_page(c, d, report), onLaterPages=lambda c, d: draw_page(c, d, report))


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: render_report_pdf.py report.json report.pdf", file=sys.stderr)
        return 2
    input_path = Path(argv[1])
    output_path = Path(argv[2])
    with input_path.open("r", encoding="utf-8") as handle:
        report = json.load(handle)
    render(report, output_path, base_dir=input_path.parent)
    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
