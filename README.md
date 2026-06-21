# ICAIRE Skills

Copy this into a new agent thread before asking it to install or use this repo:

```text
Install the ICAIRE skills by following https://github.com/life-efficient/icaire-skills/blob/main/INSTALL_FOR_AGENTS.md.
```

This repo contains task-specific Codex skills for ICAIRE team workflows.

## Skill Catalog

| Function | Skill | What it will do | Typical outputs |
| --- | --- | --- | --- |
| Leadership / Programme | `icaire-programme-lead-prepare-report` | Turn initiative notes, meeting updates, KPI data, and risks into structured reports for internal and external audiences. | Weekly status report, 100-day progress report, executive update, UNESCO/SDAIA-facing report, missing-info list. |
| Leadership / Programme | `icaire-programme-lead-track-initiatives` | Convert messy updates into initiative status records with clear owners, milestones, risks, dependencies, and blockers. | Initiative tracker rows, milestone updates, risk and blocker list, next-action register. |
| Leadership / Programme | `icaire-chief-of-staff-prepare-brief` | Prepare concise leadership briefs before meetings, decisions, or follow-ups. | Context brief, decision memo, recommended position, follow-up asks, meeting prep note. |
| Research / Policy | `icaire-research-lead-do-background-research` | Research a topic, institution, visitor, publication, or policy area using ICAIRE context and external source material when provided. | Research summary, relevance to ICAIRE, useful facts, risks, open questions, talking points. |
| Research / Policy | `icaire-research-lead-draft-white-paper` | Structure and draft white papers, literature reviews, and research notes within ICAIRE's research boundaries. | Thesis, outline, evidence plan, draft sections, limitations, review checklist. |
| Research / Policy | `icaire-policy-lead-draft-policy-brief` | Draft policy-facing material for UNESCO, SDAIA, ministries, and partners. | Problem framing, policy context, recommendation, implications, stakeholder-sensitive wording. |
| Technology / Security | `icaire-cto-plan-feature-roadmap` | Turn a product or platform idea into a practical delivery roadmap. | Feature list, phases, dependencies, technical risks, staffing needs, launch criteria. |
| Technology / Security | `icaire-cto-write-product-requirements` | Turn a product idea into clear requirements for technical delivery. | Users, use cases, user stories, acceptance criteria, non-functional requirements, release checklist. |
| Technology / Security | `icaire-ciso-conduct-security-review` | Review software, vendors, access, data handling, hosting, and deployment risk. | Security risk register, severity ratings, affected system, evidence, recommended fixes, go/no-go notes. |
| Comms / Content | `icaire-comms-lead-apply-brand` | Apply ICAIRE lockups, color, and visual identity guidance to designed outputs. | Branded report, deck, visual brief, template update, visual QA note. |
| Comms / Content | `icaire-comms-lead-build-deck` | Build or improve presentation decks for leadership, partners, workshops, reports, or public events. | Slide outline, slide copy, speaker notes, visual structure, executive polish pass. |
| Comms / Content | `icaire-comms-lead-plan-content` | Plan content across website, newsletter, social, events, and partner channels. | Content pillars, channel plan, calendar, audience, message angle, owner, approval path. |
| Comms / Content | `icaire-comms-lead-draft-website-content` | Draft website pages, news updates, activity summaries, bios, initiative pages, and announcements. | Page copy, news item, activity summary, bio, initiative description, approval note. |
| Comms / Content | `icaire-comms-lead-draft-newsletter` | Draft newsletter issues with clear editorial framing and actionable links. | Subject lines, headlines, summaries, links, calls to action, issue structure. |
| Comms / Content | `icaire-comms-lead-draft-social-posts` | Draft social posts by channel and audience. | Post copy, hook options, hashtags when useful, visual brief, approval note. |
| Comms / Content | `icaire-comms-lead-draft-announcement` | Draft official announcements for launches, visits, partnerships, events, reports, and publications. | Formal announcement, short web version, email version, quote placeholders, approval note. |
| Comms / Content | `icaire-comms-lead-review-engagement` | Review content and social performance with emphasis on engagement, learning, and next experiments. | Performance readout, what worked, what underperformed, likely causes, recommendations, experiment ideas. |
| Partnerships / Events | `icaire-partnerships-lead-research-visitor` | Prepare background research on a visitor, ambassador, speaker, partner, or institution. | Profile, relevance, prior links to ICAIRE/SDAIA/UNESCO, conversation angles, briefing questions. |
| Partnerships / Events | `icaire-partnerships-lead-draft-follow-up` | Draft follow-ups after meetings, visits, or partner conversations. | Thank-you note, recap, action items, next ask, suggested attachments. |
| Partnerships / Events | `icaire-events-lead-draft-invite` | Draft event invites, speaker invitations, ambassador visit invitations, and workshop invitations. | Formal invite, shorter email version, RSVP details, value proposition, logistics placeholders. |
| Partnerships / Events | `icaire-events-lead-prepare-event-brief` | Prepare briefing packs for events and visits. | Agenda, attendee list, purpose, speaker notes, logistics, risks, follow-up plan. |
| Ingest / Knowledge | `icaire-ingest-meeting` | Convert meeting transcripts into durable ICAIRE memory. | Meeting summary, decisions, action items, people updates, initiative updates, open questions. |
| Ingest / Knowledge | `icaire-ingest-document` | Ingest decks, PDFs, reports, policy docs, and source files into ICAIRE memory. | Document summary, key facts, extracted entities, relevant initiatives, action items, source notes. |
| Ingest / Knowledge | `icaire-ingest-person-profile` | Create or update a person profile from meetings, bios, emails, or public research. | Role, background, strengths, current work, relationship to ICAIRE, follow-up context. |
| Ingest / Knowledge | `icaire-provide-update` | Save dumped ICAIRE progress notes into the remote brain. | Page updates, task pages, open questions, unassigned items, verification report. |
| Planning / Tasks | `icaire-roadmap-tasks` | Turn remote brain progress, responsibilities, blockers, and questions into assignable task pages. | Created tasks, suggested but uncreated tasks, existing-task review, verification report. |
| Planning / Tasks | `icaire-whats-next` | Fetch the authenticated member's ICAIRE tasks and produce fanout-style prompts. | Ready prompts, blocked/waiting tasks, clarification list. |
| White Paper Production | `icaire-white-paper-write-proposal` | Draft ICAIRE white-paper proposals for leadership review while keeping scientific papers out of scope. | Proposal, abstract, scope, evidence plan, approval questions, missing criteria placeholders. |
| White Paper Production | `icaire-white-paper-coordinate-approval` | Prepare leadership approval packs, decision options, review routing, and follow-up notes for white papers. | Approval package, decision note, risks, approval criteria placeholders, follow-up actions. |
| White Paper Production | `icaire-white-paper-draft-paper` | Draft ICAIRE white-paper outlines, sections, evidence maps, and working drafts from approved proposals and sources. | Working abstract, outline, draft sections, citation placeholders, review needs. |
| White Paper Production | `icaire-white-paper-review-content` | Review white-paper drafts for grounding, completeness, scope, citations, grammar, Arabic needs, and readiness. | Review decision, blockers, evidence issues, language issues, formatting readiness. |
| White Paper Production | `icaire-white-paper-design-format` | Apply white-paper templates, brand, layout, citations, grammar cleanup, Arabic support, and visual QA. | Formatted output, design standard status, citation status, visual QA, remaining placeholders. |

## Repository Shape

When implemented, each skill should live under `skills/<skill-name>/SKILL.md`.

```text
skills/
  icaire-comms-lead-build-deck/
    SKILL.md
  icaire-ciso-conduct-security-review/
    SKILL.md
automations/
  icaire-daily-update/
    automation.toml
```

The install guide is the source of truth for agent setup.
