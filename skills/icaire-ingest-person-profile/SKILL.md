---
name: icaire-ingest-person-profile
description: Create or update ICAIRE person profiles from meetings, bios, emails, notes, or public research. Use when the user asks to save, enrich, or refresh a person's role, background, strengths, current work, relationship to ICAIRE, or follow-up context.
---

# ICAIRE Ingest: Person Profile

Create or update durable ICAIRE person profiles from source material while
preserving what is known, what changed, and what still needs confirmation.

## Contract

- Start from the person, source material, and intended use: meeting prep,
  relationship tracking, follow-up, stakeholder mapping, or durable memory.
- Use BigBrain or the ICAIRE MCP connector to check for an existing person page,
  prior meetings, related organizations, initiatives, and relationship history.
- Prefer the remote ICAIRE MCP connector for remote-brain writes when it is
  available; use `people/...` paths relative to the remote `cortex/` root.
- Before choosing paths, call ICAIRE MCP `filing_rules` and follow the compiled
  `FILING.md` guidance it returns. If that tool is unavailable, list and read
  the relevant `FILING.md` files directly; do not expect a page named
  `filing_rules` to exist.
- Use public web research only when current or external facts are needed and
  the user has not supplied enough source material; cite sources for external
  claims.
- Separate confirmed profile facts from interpretation, relationship context,
  and follow-up hypotheses.
- Verify any created or updated person page by reading it back before claiming
  completion.

## Workflow

1. Identify the person and source.
   - Capture name, role, organization, source type, date, and why the profile is
     being created or updated.
   - Resolve likely duplicates or name variants before writing.
2. Gather existing context.
   - Call ICAIRE MCP `filing_rules` before choosing the person page path or
     adjacent page updates.
   - Search BigBrain or ICAIRE MCP for existing `people` pages, meetings,
     organizations, initiatives, follow-ups, and prior relationship notes.
   - Read the current person page before editing when one exists.
3. Extract profile updates.
   - Record role, organization, background, expertise, interests, current work,
     relationship to ICAIRE, meeting history, commitments, follow-up context,
     sensitivities, and open questions.
   - Mark whether each important field comes from the supplied source, existing
     ICAIRE memory, or external research.
4. Write the person profile.
   - Create or update a `people/*.md` page using the existing ICAIRE page shape.
   - Keep stable current facts in the main body and dated changes under
     `## Timeline`.
   - Link or mention related organizations, meetings, initiatives, and follow-up
     actions when useful.
5. Update adjacent memory only when needed.
   - Add organization, initiative, meeting, or inbox updates only when the
     source materially changes durable knowledge beyond the person page.
   - Keep uncertain relationship interpretations as open questions or review
     notes.
6. Verify and report.
   - Read the person page after writing.
   - Report profile fields updated, unresolved identity questions, missing
     sources, and suggested follow-up.

## Output

Return an ingestion report with:

- `Created Or Updated`: person page and any related pages changed.
- `Profile Summary`: role, organization, background, and current work.
- `Relationship To ICAIRE`: meetings, initiatives, commitments, and relevance.
- `Strengths Or Expertise`: grounded in source material.
- `Follow-Up Context`: next ask, sensitivities, and relationship notes.
- `Open Questions`: identity, role, contact, or source gaps.
- `Verification`: pages read back or checks performed.

## Guardrails

- Do not invent biographical facts, titles, relationships, or contact details.
- Do not merge two people with similar names without evidence.
- Do not publish sensitive relationship notes as public-facing bios.
- Do not turn weak impressions into durable facts; label them as impressions or
  questions when they are useful.
- Do not overwrite a richer existing profile with a thinner source summary.
- Do not claim the profile is current when external research was needed but not
  performed or source access failed.
- Do not bypass the MCP `filing_rules` tool by guessing from stale local
  conventions or by reading a nonexistent `filing_rules` page.
