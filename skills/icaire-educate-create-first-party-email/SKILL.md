---
name: icaire-educate-create-first-party-email
description: Create ICAIRE-owned ICAIRE Educate campaign emails as MCP-backed sendable_email items. Use when drafting, creating, updating, or scheduling announcement, one week reminder, three day reminder, same day reminder, or other first-party Educate outreach emails sent from ICAIRE.
---

# ICAIRE Educate: Create First-Party Email

Create ICAIRE-owned `sendable_email` campaign items for the Educate outreach
system. Use `icaire-educate-create-campaign-email` for the shared body format.

## Email Types

Default sequence:

- announcement
- one week reminder
- three day reminder
- same day reminder

For each item, set a clear `name`, `subject`, `preview_text`, `body_markdown`,
`publish_date` or send date, `sequence_order`, `status`, and any relevant
recipient `filters`.

## Workflow

1. Read the campaign map and registration facts.
2. Check existing campaign items through ICAIRE Educate MCP.
3. Draft the email with `icaire-educate-create-campaign-email`.
4. Match urgency to the date without pressure tactics.
5. Use variables only if the Educate send path supports them and the user has
   approved their use.
6. Create or update the `sendable_email` item through MCP.
7. Read the item back through MCP and verify fields.

## Reminder Guidance

- Announcement: explain why the programme matters and who should register.
- One week: focus on planning and practical details.
- Three day: focus on the last preparation window.
- Same day: focus on logistics, joining details, and immediate CTA.

## Output

Return:

- `Email Type`
- `Subject`
- `Preview Text`
- `Body Markdown`
- `MCP Item`
- `Verification`

## Guardrails

- Do not send test or live emails unless the user explicitly asks.
- Do not use SQL migrations to create campaign email items by default.
- Do not add unsupported personalisation variables.
- Do not change audience filters without reporting the change.
