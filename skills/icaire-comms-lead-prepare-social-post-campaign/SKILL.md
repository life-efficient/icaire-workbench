---
name: icaire-comms-lead-prepare-social-post-campaign
description: Prepare a multi-item ICAIRE social post campaign with planned dates, campaign ordering, text posts, visual posts, video variants, partner-share copy when needed, QR/link validation, and seed-ready outreach records. Use when the user asks to create, improve, schedule, seed, or package multiple ICAIRE social posts as a campaign.
---

# ICAIRE Comms Lead: Prepare Social Post Campaign

Prepare a coherent campaign made of multiple social post items. This skill
plans the sequence, then applies `icaire-comms-lead-prepare-social-post` to each
individual social item.

## Coordinate With Existing Skills

- Use `icaire-comms-lead-prepare-social-post` for each individual text, visual,
  or video social item.
- Use `icaire-comms-lead-draft-social-posts` when the campaign needs copy angle
  exploration before individual items are prepared.
- Use `icaire-comms-lead-apply-brand` when the campaign needs visual assets,
  campaign templates, lockups, or brand QA.

## Campaign Inputs

Collect or infer:

- campaign objective and audience
- programme, initiative, event, or announcement being promoted
- destination URL and required QR behavior
- target channels and formats
- launch date or publishing window
- item mix: text posts, visual posts, video posts, carousel posts, partner-share
  emails, or other outreach items
- whether the result should be seeded into ICAIRE Educate outreach

If the source facts, launch date, URL, or campaign identity are unclear, query
ICAIRE Cortex or BigBrain before drafting.

## Workflow

1. Build the campaign map.
   - Define the campaign name, audience, CTA, launch date, posting window, and
     item types.
   - Decide the display order before creating assets. In ICAIRE Educate
     outreach, the campaign order should match planned dates first and sequence
     order second.
2. Plan the timeline.
   - Spread planned dates before the launch or registration deadline.
   - Use `publish_date` for social posts and partner-share emails.
   - Preserve existing send dates for sendable emails; do not add send controls
     to non-email items.
3. Prepare each social item.
   - For each planned social item, apply
     `icaire-comms-lead-prepare-social-post`.
   - Ensure every visual or video item has accompanying description text, not
     only an image.
   - Ensure every QR code points to the confirmed destination URL and has been
     decoded or otherwise verified.
4. Prepare partner-share emails when requested.
   - Treat partner-share emails as stored copy for third parties to send.
   - Include subject and body text, but no Resend/test/live send controls.
   - Include a copy-ready raw content version.
5. Prepare media packages.
   - Attach multiple media records when an item needs image and video versions.
   - Use explicit display order, with the static image first when it is the
     review anchor and the motion version second unless the user prefers video
     first.
   - For motion graphics, use `icaire-comms-lead-prepare-social-post` and its
     Remotion workflow for every item. Keep the same CTA and QR target as the
     static design.
   - Do not batch-create social motion graphics through ffmpeg-only image
     transforms. Remotion compositions are the source of truth; rendered MP4s
     are the distribution output.
6. Seed or implement.
   - For ICAIRE Educate outreach, seed campaign items into
     `outreach_campaign_items` and media into `outreach_campaign_media`.
   - Use stable IDs, `type = 'social_post'` for social items, and
     `type = 'third_party_email'` for partner emails.
   - Use `media_kind = 'image'` or `media_kind = 'video'`.
   - Add a follow-up migration when an earlier seed may already have run, rather
     than only editing an old migration.
   - Mirror seed content in local fallback data if the app uses fallback state.
7. Verify.
   - Review generated static assets and videos for readability, collisions, and
     QR placement.
   - Verify the destination URL encoded by QR codes.
   - Run relevant tests and builds after schema, seed, media, or UI changes.
   - Commit and push according to the target repo's contribution rules.

## Output

Default to this structure:

- `Campaign Map`: name, audience, CTA, destination URL, channels
- `Timeline`: item order, planned date, type, platform
- `Items`: prepared copy, caption, description text, media paths, QR status
- `Seed Plan`: campaign item rows and media rows, or files changed
- `Verification`: visual checks, QR checks, tests/builds
- `Review Notes`: approvals, handles, partner tags, claims, or launch details
  still needing confirmation

## Guardrails

- Do not publish social content automatically.
- Do not send third-party emails; prepare copy only.
- Do not use unrelated campaign identity, palettes, logos, or slogans.
- Do not let social posts inherit email send controls.
- Do not seed campaign items without planned dates and sequence order.
- Do not leave visual posts without accompanying body or description text.
- Do not claim assets are ready without visual or frame-level inspection.
