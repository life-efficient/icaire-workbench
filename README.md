# ICAIRE Skills

Copy this into a new agent thread before asking it to install or use this repo:

```text
Install the ICAIRE skills repo from https://github.com/life-efficient/icaire-skills. Clone or update it under ~/projects/icaire-skills, then read ~/projects/icaire-skills/INSTALL_FOR_AGENTS.md and follow it exactly. That install guide also installs the public Everyday-Skills repo, including /skillify. Do not assume any skills are installed until you have verified the local skill paths.
```

This repo contains task-specific Codex skills for ICAIRE team workflows. The catalog below tracks planned and implemented skills.

## Required Companion Repo

ICAIRE skills are intended to be installed alongside the public Everyday-Skills pack:

- Repo: `https://github.com/life-efficient/Everyday-Skills`
- Install guide: `INSTALL_FOR_AGENTS.md` in that repo
- Important shared skill: `/skillify`

Follow this repo's [INSTALL_FOR_AGENTS.md](INSTALL_FOR_AGENTS.md) first; it includes the companion install step.

## Skill Catalog

| Function | Skill | What it will do | Typical outputs | Status |
| --- | --- | --- | --- | --- |
| Leadership / Programme | `icaire-programme-lead-prepare-report` | Turn initiative notes, meeting updates, KPI data, and risks into structured reports for internal and external audiences. | Weekly status report, 100-day progress report, executive update, UNESCO/SDAIA-facing report, missing-info list. | Implemented |
| Leadership / Programme | `icaire-programme-lead-track-initiatives` | Convert messy updates into initiative status records with clear owners, milestones, risks, dependencies, and blockers. | Initiative tracker rows, milestone updates, risk and blocker list, next-action register. | Implemented |
| Leadership / Programme | `icaire-chief-of-staff-prepare-brief` | Prepare concise leadership briefs before meetings, decisions, or follow-ups. | Context brief, decision memo, recommended position, follow-up asks, meeting prep note. | Implemented |
| Research / Policy | `icaire-research-lead-do-background-research` | Research a topic, institution, visitor, publication, or policy area using ICAIRE context and external source material when provided. | Research summary, relevance to ICAIRE, useful facts, risks, open questions, talking points. | Implemented |
| Research / Policy | `icaire-research-lead-draft-white-paper` | Structure and draft white papers, literature reviews, and research notes within ICAIRE's research boundaries. | Thesis, outline, evidence plan, draft sections, limitations, review checklist. | Implemented |
| Research / Policy | `icaire-policy-lead-draft-policy-brief` | Draft policy-facing material for UNESCO, SDAIA, ministries, and partners. | Problem framing, policy context, recommendation, implications, stakeholder-sensitive wording. | Implemented |
| Technology / Security | `icaire-cto-plan-feature-roadmap` | Turn a product or platform idea into a practical delivery roadmap. | Feature list, phases, dependencies, technical risks, staffing needs, launch criteria. | Implemented |
| Technology / Security | `icaire-cto-write-product-requirements` | Turn a product idea into clear requirements for technical delivery. | Users, use cases, user stories, acceptance criteria, non-functional requirements, release checklist. | Implemented |
| Technology / Security | `icaire-ciso-conduct-security-review` | Review software, vendors, access, data handling, hosting, and deployment risk. | Security risk register, severity ratings, affected system, evidence, recommended fixes, go/no-go notes. | Implemented |
| Comms / Content | `icaire-comms-lead-build-deck` | Build or improve presentation decks for leadership, partners, workshops, reports, or public events. | Slide outline, slide copy, speaker notes, visual structure, executive polish pass. | Implemented |
| Comms / Content | `icaire-comms-lead-plan-content` | Plan content across website, newsletter, social, events, and partner channels. | Content pillars, channel plan, calendar, audience, message angle, owner, approval path. | Implemented |
| Comms / Content | `icaire-comms-lead-draft-website-content` | Draft website pages, news updates, activity summaries, bios, initiative pages, and announcements. | Page copy, news item, activity summary, bio, initiative description, approval note. | Implemented |
| Comms / Content | `icaire-comms-lead-draft-newsletter` | Draft newsletter issues with clear editorial framing and actionable links. | Subject lines, headlines, summaries, links, calls to action, issue structure. | Implemented |
| Comms / Content | `icaire-comms-lead-draft-social-posts` | Draft social posts by channel and audience. | Post copy, hook options, hashtags when useful, visual brief, approval note. | Implemented |
| Comms / Content | `icaire-comms-lead-draft-announcement` | Draft official announcements for launches, visits, partnerships, events, reports, and publications. | Formal announcement, short web version, email version, quote placeholders, approval note. | Implemented |
| Comms / Content | `icaire-comms-lead-review-engagement` | Review content and social performance with emphasis on engagement, learning, and next experiments. | Performance readout, what worked, what underperformed, likely causes, recommendations, experiment ideas. | Implemented |
| Partnerships / Events | `icaire-partnerships-lead-research-visitor` | Prepare background research on a visitor, ambassador, speaker, partner, or institution. | Profile, relevance, prior links to ICAIRE/SDAIA/UNESCO, conversation angles, briefing questions. | Implemented |
| Partnerships / Events | `icaire-partnerships-lead-draft-follow-up` | Draft follow-ups after meetings, visits, or partner conversations. | Thank-you note, recap, action items, next ask, suggested attachments. | Implemented |
| Partnerships / Events | `icaire-events-lead-draft-invite` | Draft event invites, speaker invitations, ambassador visit invitations, and workshop invitations. | Formal invite, shorter email version, RSVP details, value proposition, logistics placeholders. | Implemented |
| Partnerships / Events | `icaire-events-lead-prepare-event-brief` | Prepare briefing packs for events and visits. | Agenda, attendee list, purpose, speaker notes, logistics, risks, follow-up plan. | Implemented |
| Ingest / Knowledge | `icaire-ingest-meeting` | Convert meeting transcripts into durable ICAIRE memory. | Meeting summary, decisions, action items, people updates, initiative updates, open questions. | Implemented |
| Ingest / Knowledge | `icaire-ingest-document` | Ingest decks, PDFs, reports, policy docs, and source files into ICAIRE memory. | Document summary, key facts, extracted entities, relevant initiatives, action items, source notes. | Implemented |
| Ingest / Knowledge | `icaire-ingest-person-profile` | Create or update a person profile from meetings, bios, emails, or public research. | Role, background, strengths, current work, relationship to ICAIRE, follow-up context. | Implemented |

## Repository Shape

When implemented, each skill should live under `skills/<skill-name>/SKILL.md`.

```text
skills/
  icaire-comms-lead-build-deck/
    SKILL.md
  icaire-ciso-conduct-security-review/
    SKILL.md
```

The install guide is the source of truth for agent setup.
