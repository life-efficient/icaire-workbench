---
name: icaire-reportify
description: Turn ICAIRE notes, updates, evidence, risks, and source material into polished structured reports and PDF deliverables. Use when preparing status reports, executive updates, partner-facing reports, UNESCO/SDAIA-facing reports, policy-style briefs, or missing-information lists.
---

# ICAIRE Reportify

Use this skill to turn scattered ICAIRE material into a report that a leader,
teammate, partner, or external audience can review, send, or use to request
missing details. The default deliverable is a polished PDF plus a concise chat
summary.

## Contract

- Start from the report audience, date range, and decision or update need.
- Use BigBrain or the ICAIRE MCP connector for ICAIRE facts, people, meetings,
  initiatives, source context, and prior language when the user has not supplied
  enough material.
- Separate confirmed facts from assumptions, inferred status, and open
  questions.
- Keep the report format appropriate to the audience: concise for executive
  readers, more detailed for operational handoff, and carefully worded for
  external UNESCO, SDAIA, ministry, or partner audiences.
- Produce a visually polished PDF when the user asks for a report unless they
  explicitly request chat-only output.
- Put the canonical ICAIRE and UNESCO lockups at the top of report PDFs when
  the repo assets are available.
- End with the information still needed if the source material is incomplete.

## Workflow

1. Identify the requested report type, audience, reporting period, and expected
   level of detail.
2. Gather the source material the user provided. If key ICAIRE context is
   missing, query BigBrain or the ICAIRE MCP connector before drafting.
3. Extract initiatives, milestones, KPI or evidence points, decisions, risks,
   blockers, dependencies, asks, source claims, and open questions.
4. Group material by initiative, workstream, strategic priority, evidence theme,
   or audience need, depending on the report type.
5. Draft the report with clear status language: what changed, why it matters,
   what is at risk, and what needs leadership attention.
6. Add a missing-information section with specific questions, owners, or source
   material needed to complete the report.
7. Convert the report into the JSON shape below and render the PDF with
   `scripts/render_report_pdf.py`.
8. Render the PDF pages to PNG with Poppler (`pdftoppm`) when available and
   inspect the first page plus any dense pages for spacing, clipping, and
   legibility.
9. Verify that every sensitive claim is supported by provided material or
   retrieved ICAIRE context, and mark anything uncertain.

## PDF Rendering

Use the bundled script from this skill directory:

```sh
python3 scripts/render_report_pdf.py report.json report.pdf
```

If the local Python does not have ReportLab, prefer the Codex bundled Python
runtime when available. If Poppler is available, render for visual inspection:

```sh
pdftoppm -png report.pdf report-page
```

The PDF should look like a polished ICAIRE report, not a raw chat transcript.
Use concise executive language, short sections, strong hierarchy, and visible
attention items.

ICAIRE's primary brand color is `#4A9549`. Use this as the primary accent color
for report PDFs and avoid reverting ICAIRE report styling to blue.

Use local untracked brand lockups for report headers when available:

- report-ready lockups: `assets/brand/report/icaire-lockup.png` and
  `assets/brand/report/unesco-lockup.png`

Do not commit logo files or ad hoc downloaded assets to the skills repo.

### Report JSON Shape

The renderer accepts this shape. Fields may be omitted when not relevant, but do
not omit `title`, `audience`, `period`, or `executive_summary`.

```json
{
  "title": "ICAIRE Internal Status Report",
  "audience": "Internal leadership",
  "period": "June 17-18, 2026",
  "classification": "Internal",
  "prepared_for": "ICAIRE leadership",
  "prepared_by": "ICAIRE",
  "executive_summary": [
    "Short paragraph or bullet grounded in source material."
  ],
  "highlights": [
    {"label": "Portfolio", "value": "21 initiatives"},
    {"label": "Anchor", "value": "GFEAI 2026"}
  ],
  "sections": [
    {
      "title": "Confirmed Updates",
      "items": [
        {
          "heading": "Reporting",
          "body": "Confirmed status or update.",
          "status": "confirmed"
        }
      ]
    }
  ],
  "risks": [
    {"title": "KPI alignment", "severity": "high", "body": "Risk detail."}
  ],
  "decisions_needed": [
    "Decision or leadership ask."
  ],
  "missing_information": [
    "Specific source material, owner, date, KPI, or decision still needed."
  ],
  "assumptions": [
    "Assumption or source limit."
  ],
  "sources": [
    "Remote ICAIRE: ops/icaire-portfolio-overview.md"
  ]
}
```

## Guardrails

- Do not invent KPI values, dates, owners, partner positions, approvals, or
  initiative status.
- Do not hardcode ICAIRE project facts into the skill; retrieve current context
  when needed.
- Do not bury risks or blockers in positive narrative. Make leadership-attention
  items visible.
- Do not use external-facing language for internal-only uncertainty unless the
  user explicitly asks for a candid internal version.
- Do not claim a report is final when source material is incomplete.
- Do not deliver a PDF without checking that it opens and the rendered pages are
  legible. If rendering tools are unavailable, say that visual verification was
  not possible.

## Output Expectations

Return:

- the PDF path
- a concise chat summary of the report
- a note on source limits and visual verification

The PDF should include, when useful:

- title, audience, and reporting period
- executive summary
- initiative or workstream updates
- milestone and KPI evidence
- risks, blockers, dependencies, and mitigations
- decisions needed or leadership asks
- missing-information list
- short note on assumptions and source limits
