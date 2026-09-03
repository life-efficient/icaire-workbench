# ICAIRE Workbench

Copy this into Codex (recommended) or Claude Code

```text
Install the ICAIRE workbench by following https://github.com/life-efficient/icaire-workbench/blob/main/INSTALL_FOR_AGENTS.md.
```

This repo contains task-specific agent skills for ICAIRE team workflows. Codex
is the recommended, first-class setup; Claude Code is also supported with the
additional manual steps called out in the install guide.

ICAIRE uses a shared remote brain. A setup agent or operator provisions the
workbench, installs the selected skills, registers the ICAIRE Cortex MCP, and
performs the runtime checks. A team member only completes browser OAuth,
answers onboarding questions, and uses the installed skills. Team members do
not need to install or operate BigBrain, Git, GitHub, Codex, or Claude setup
CLIs.

The authenticated remote dashboard is the member-facing browser surface for
remote ICAIRE pages, tasks, and approved graph views. Local filesystem and
file-registry Explorer features, local brain roots, and local paths are not
part of that UI.

## Skill Catalog

### General Purpose Skills

These are cross-team skills every ICAIRE team member should have available.

#### Ingest / Knowledge

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-ingest-meeting` | Convert meeting transcripts into durable ICAIRE memory. | Meeting summary, decisions, action items, people updates, initiative updates, open questions. |
| `icaire-ingest-document` | Ingest decks, PDFs, reports, policy docs, and source files into ICAIRE memory. | Document summary, key facts, extracted entities, relevant initiatives, action items, source notes. |
| `icaire-provide-update` | Save dumped ICAIRE progress notes into the remote brain. | Page updates, task pages, open questions, unassigned items, verification report. |

#### Planning / Tasks

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-roadmap-tasks` | Turn remote brain progress, responsibilities, blockers, and questions into assignable task pages. | Created tasks, suggested but uncreated tasks, existing-task review, verification report. |
| `icaire-team-onboarding` | Onboard an ICAIRE teammate after setup, update their profile, and capture first tasks. | Profile update, ready or underspecified task pages, setup blockers, verification read-back. |
| `icaire-whats-next` | Fetch the authenticated member's ICAIRE tasks and summarize the next work as a numbered list split by execution mode. | Ready agent/interactive work, user-only actions, blocked/waiting tasks, clarification list. |
| `icaire-fanout-tasks` | Launch agent work sessions from ICAIRE task pages using self-contained handoff prompts. | Launched sessions, user-only actions, needs-specification list. |
| `icaire-status` | Fetch the authenticated member's ICAIRE tasks and summarize status across open, waiting, blocked, and completed work when requested. | Task counts, ready tasks, blocked items, waiting items, recommended focus. |
| `icaire-plan-standup` | Prepare a standup run-through from the member's recent completed work, active tasks, blockers, and follow-up context. | Achievements from the last 24 hours, possible mentions, blockers, today's focus, suggested script. |
| `sync-board-and-brain` | Reconcile ICAIRE Board with the remote brain from Board state, brain tasks, and recent ICAIRE-relevant agent sessions. | “Things that I suggest updating in the brain,” “Things that I suggest updating in the board,” and “Questions,” each as bullet points. |
| `icaire-page-visibility` | Inspect or change public visibility for one ICAIRE remote-brain page when a dedicated visibility capability is available. | Final visibility, public URL when published, or exact missing capability if publication tooling is unavailable. |
| `icaire-dashboard` | Open the remote ICAIRE dashboard in the user's browser. | Browser tab at the auth-gated ICAIRE dashboard, dashboard URL fallback. |
| `icaire-skill-catalog` | Show the ICAIRE workbench catalog and install additional role-specific skills from this repo later. | Catalog by function, role-specific recommendations, installed skill symlinks, verification report. |
| `icaire-check-update` | Check for ICAIRE workbench repo updates, apply safe release/upstream changes, and refresh local skills and automations. | Update result, refreshed skills, refreshed automations, validation report. |
| `icaire-contribute` | Update an existing ICAIRE skill or add a new skill through a validated pull request. | Branch, skill files, README catalog update, validation report, pull request. |

#### Reporting

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-reportify` | Turns ICAIRE notes, updates, evidence, risks, and source material into structured reports for internal and external audiences. | Status report, executive update, partner-facing report, UNESCO/SDAIA-facing report, missing-info list, PDF. |
| `icaire-deckify` | Builds or improves presentation decks for leadership, partners, workshops, reports, internal sessions, or public events. | Slide outline, slide copy, speaker notes, visual structure, executive polish pass, visual QA. |

#### Language / Documents

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-translate` | Translate ICAIRE material between English and Arabic across documents, decks, PDFs, PowerPoint, Word, and web-page copy. | Arabic or English draft, bilingual table, reviewer notes, format limits, approval needs. |

### Role Specific Skills

These skills are organized by the department or function most likely to use them.

#### Leadership / Programme

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-programme-lead-track-initiatives` | Convert messy updates into initiative status records with clear owners, milestones, risks, dependencies, and blockers. | Initiative tracker rows, milestone updates, risk and blocker list, next-action register. |
| `icaire-chief-of-staff-prepare-brief` | Prepare concise leadership briefs before meetings, decisions, or follow-ups. | Context brief, decision memo, recommended position, follow-up asks, meeting prep note. |

#### Research / Policy

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-white-paper-write-proposal` | Draft ICAIRE white-paper proposals for leadership review while keeping scientific papers out of scope. | Proposal, abstract, scope, evidence plan, approval questions, missing criteria placeholders. |
| `icaire-white-paper-coordinate-approval` | Prepare leadership approval packs, decision options, review routing, and follow-up notes for white papers. | Approval package, decision note, risks, approval criteria placeholders, follow-up actions. |
| `icaire-research-lead-do-background-research` | Research a topic, institution, visitor, publication, or policy area using ICAIRE context and external source material when provided. | Research summary, relevance to ICAIRE, useful facts, risks, open questions, talking points. |
| `icaire-white-paper-draft-paper` | Draft ICAIRE white-paper outlines, sections, evidence maps, and working drafts from approved proposals and sources. | Working abstract, outline, draft sections, citation placeholders, review needs. |
| `icaire-white-paper-review-content` | Review white-paper drafts for grounding, completeness, scope, citations, grammar, Arabic needs, and readiness. | Review decision, blockers, evidence issues, language issues, formatting readiness. |
| `icaire-white-paper-design-format` | Apply white-paper templates, brand, layout, citations, grammar cleanup, Arabic support, and visual QA. | Formatted output, design standard status, citation status, visual QA, remaining placeholders. |

#### Technology / Security

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-cto-plan-feature-roadmap` | Turn a product or platform idea into a practical delivery roadmap. | Feature list, phases, dependencies, technical risks, staffing needs, launch criteria. |
| `icaire-cto-write-product-requirements` | Turn a product idea into clear requirements for technical delivery. | Users, use cases, user stories, acceptance criteria, non-functional requirements, release checklist. |
| `icaire-ciso-conduct-security-review` | Review software, vendors, access, data handling, hosting, and deployment risk. | Security risk register, severity ratings, affected system, evidence, recommended fixes, go/no-go notes. |

#### Comms

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-comms-lead-apply-brand` | Apply ICAIRE lockups, color, and visual identity guidance to designed outputs. | Branded report, deck, visual brief, template update, visual QA note. |
| `icaire-comms-lead-plan-content` | Plan content across website, newsletter, social, events, and partner channels. | Content pillars, channel plan, calendar, audience, message angle, owner, approval path. |
| `icaire-comms-lead-plan-social-content` | Filter recent ICAIRE Brain updates and rank the next public-interest social ideas. | Source filter, ranked batch, public hooks, audience, evidence, dependencies, production handoff. |
| `icaire-comms-lead-draft-website-content` | Draft website pages, news updates, activity summaries, bios, initiative pages, and announcements. | Page copy, news item, activity summary, bio, initiative description, approval note. |
| `icaire-comms-lead-draft-newsletter` | Draft newsletter issues with clear editorial framing and actionable links. | Subject lines, headlines, summaries, links, calls to action, issue structure. |
| `icaire-comms-lead-draft-social-posts` | Draft social posts by channel and audience. | Post copy, hook options, hashtags when useful, visual brief, approval note. |
| `icaire-comms-lead-produce-social-content-batch` | Draft and package the next ICAIRE social batch in the standardized weekly folder and ZIP format. | XLSX, boxed PDF review, landscape visuals, README, ZIP, visual QA, review handoff. |
| `icaire-educate-create-programme-campaign` | Route a complete ICAIRE Educate programme campaign through the Educate MCP. | Campaign map, timeline, first-party emails, third-party emails, social posts, media, MCP read-back verification. |
| `icaire-educate-create-campaign-email` | Apply the shared ICAIRE Educate email format for first-party and third-party campaign emails. | Subject, preview text, body markdown, CTA URL, logo/header note, ICAIRE signoff. |
| `icaire-educate-create-first-party-email` | Create ICAIRE-owned Educate `sendable_email` campaign items. | Announcement and reminder emails, send dates, filters, MCP item verification. |
| `icaire-educate-create-third-party-email` | Create partner-ready Educate `third_party_email` forwarding copy. | Partner-specific subject, forwarding angle, body markdown, no recipient variables, MCP item verification. |
| `icaire-educate-find-campaign-partners` | Research and brief partners for ICAIRE Educate forwarding campaigns. | Recommended partners, relevance, audience fit, forwarding ask, third-party email angles. |
| `icaire-educate-create-social-post` | Create complete Educate `social_post` campaign items. | Post body, caption, CTA, infographic, motion graphic, media upload, MCP read-back verification. |
| `icaire-educate-review-social-posts` | Review current Educate `social_post` items one by one with user feedback before advancing. | Inline post and media review, approvals, requested edits, MCP read-back status, final review summary. |
| `icaire-learn-reply-to-forum-posts` | Draft batches of replies to ICAIRE Learn discussion posts and send only after explicit approval. | Unanswered-thread queue, full reply drafts, approval gate, MCP send and read-back report. |
| `icaire-educate-create-social-infographic` | Create static ICAIRE Educate social campaign visuals. | Image asset, dimensions, CTA URL, QR verification, visual inspection. |
| `icaire-educate-create-social-motion-graphic` | Create animated ICAIRE Educate social campaign assets. | MP4 asset, immediate CTA/QR visibility, gradual element reveals, frame inspection. |
| `icaire-comms-lead-draft-announcement` | Draft official announcements for launches, visits, partnerships, events, reports, and publications. | Formal announcement, short web version, email version, quote placeholders, approval note. |

#### Partnerships / Events

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-partnerships-lead-research-visitor` | Prepare background research on a visitor, ambassador, speaker, partner, or institution. | Profile, relevance, prior links to ICAIRE/SDAIA/UNESCO, conversation angles, briefing questions. |
| `icaire-partnerships-lead-draft-follow-up` | Draft follow-ups after meetings, visits, or partner conversations. | Thank-you note, recap, action items, next ask, suggested attachments. |
| `icaire-events-lead-draft-invite` | Draft event invites, speaker invitations, ambassador visit invitations, and workshop invitations. | Formal invite, shorter email version, RSVP details, value proposition, logistics placeholders. |
| `icaire-events-lead-prepare-event-brief` | Prepare briefing packs for events and visits. | Agenda, attendee list, purpose, speaker notes, logistics, risks, follow-up plan. |

#### Secretarial

| Skill | What it will do | Typical outputs |
| --- | --- | --- |
| `icaire-secretarial-formalize-arabic` | Rewrite rough or translated content into formal professional government Arabic while preserving meaning. | Formalized Arabic, meaning-preservation notes, review flags, side-by-side comparison. |
| `icaire-secretarial-draft-speaker-notes` | Draft grounded speaker notes from supplied material for slides, meetings, visits, panels, or briefings. | Speaker notes, key messages, opening and closing points, source basis, review flags. |
| `icaire-secretarial-make-speech` | Draft keynote, opening, closing, or panel-discussion speech content from supplied material. | Draft remarks, panel points, Q&A prep, tone notes, approval flags. |
| `icaire-secretarial-add-signature` | Insert an approved signature asset into Word or PowerPoint files with signer and placement controls. | Edited file or manual insertion instructions, signer, placement, verification, constraints. |

## Repository Shape

When implemented, each skill should live under `skills/<skill-name>/SKILL.md`.

```text
skills/
  icaire-deckify/
    SKILL.md
  icaire-ciso-conduct-security-review/
    SKILL.md
automations/
  icaire-share-updates/
    automation.toml
  sync-board-and-brain/
    automation.toml
  icaire-prepare-standup/
    automation.toml
  icaire-check-update/
    automation.toml
```

The install guide is the source of truth for agent setup.

Granola discovery is intentionally not packaged here. One machine-wide
BigBrain router discovers each meeting once and applies ICAIRE's approved brain
profile and ingestion policy when ICAIRE is the destination.
