---
name: icaire-educate-create-third-party-email
description: Create partner-ready ICAIRE Educate third_party_email campaign items for forwarding by organisations, institutions, speakers, or collaborators. Use when drafting, personalising, creating, or updating copy that a partner will send to their own audience for an ICAIRE Educate programme or registration campaign.
---

# ICAIRE Educate: Create Third-Party Email

Create `third_party_email` campaign items for partners to forward. Use
`icaire-educate-create-campaign-email` for the shared email structure, then
personalise the context for the partner and their audience.

## Partner Context

Before drafting, confirm or research:

- partner organisation name and mission
- audience relationship to the programme
- why the programme is relevant to their audience
- preferred forwarding angle
- approvals, named contacts, and co-branding permissions only when verified

If partner context is missing, use `icaire-educate-find-campaign-partners` or
read ICAIRE context before drafting.

## Requirements

- Do not include recipient personalisation variables.
- Do not include Resend/test/live send controls.
- Make the email copy-ready for the partner to paste or forward.
- Personalise the opening and value proposition to the partner.
- Include the confirmed registration URL and one clear CTA.
- Include ICAIRE signoff or a forwarding note that preserves ICAIRE ownership.

## MCP Write Contract

- Create or update a `third_party_email` item through ICAIRE Educate MCP.
- Set `subject`, `preview_text`, `body_markdown`, `publish_date`,
  `sequence_order`, and `status`.
- Read back the created item and verify there are no recipient variables.

## Output

Return:

- `Partner`
- `Forwarding Angle`
- `Subject`
- `Preview Text`
- `Body Markdown`
- `MCP Item`
- `Verification`

## Guardrails

- Do not claim the partner has agreed to send unless that is verified.
- Do not invent named partner contacts.
- Do not add recipient merge fields or personalisation variables.
- Do not send emails.
