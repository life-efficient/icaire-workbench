---
name: icaire-comms-lead-produce-social-media
description: Produce ICAIRE social media assets as static infographic images and Remotion motion graphics. Use when the user asks to create, regenerate, seed, or verify ICAIRE campaign media for outreach posts.
---

# ICAIRE Comms Lead: Produce Social Media

Create production-ready ICAIRE campaign media, not just post copy. Use this
skill when a campaign needs static infographic images, QR-code visuals, motion
graphic variants, and ICAIRE Educate media seed rows.

## Contract

- Start from approved or draft campaign facts: title, audience, dates, venue,
  CTA, destination URL, route assumptions, and claims to avoid.
- Produce at least one static image and one Remotion-rendered MP4 for each
  campaign item unless the user explicitly narrows the media mix.
- Use ICAIRE brand assets from the target app or approved brand folder; do not
  improvise a new logo, lockup, or unrelated campaign identity.
- Keep Remotion source and temporary working files outside the app repo. Commit
  only rendered app assets and seed/database/code changes needed by the app.
- If seeding into ICAIRE Educate, attach media through
  `outreach_campaign_media` with image display order before video display
  order.

## Workflow

1. Gather the source campaign.
   - Read the relevant campaign task, meeting note, registration page, and
     existing outreach campaign rows.
   - Confirm the exact destination URL before generating QR codes.
   - Identify every campaign item that needs media and preserve planned dates,
     sequence order, status, platform, caption, and post text.
2. Build static infographic images.
   - Use a deterministic local script, usually HTML/CSS rendered with
     Playwright, for 1080x1350 LinkedIn/X-friendly visuals unless another
     format is requested.
   - Include the ICAIRE or UNESCO/ICAIRE lockup, a clear title, a short message,
     CTA, QR code when useful, and a footer with ICAIRE channel/site details.
   - Generate QR codes from the confirmed destination URL and keep QR placement
     away from text, edges, and logos.
   - Save review copies under the task `outputs/` folder and app copies under a
     stable app asset path such as `public/assets/outreach/`.
3. Inspect static images.
   - Create a contact sheet when there are multiple variants.
   - Visually inspect for clipped text, logo distortion, cramped QR codes,
     footer collisions, unreadable contrast, and wrong claims.
   - Regenerate before moving to video if any static image has layout defects.
4. Build Remotion motion graphics.
   - Create a temporary Remotion workspace under the task `work/` folder.
   - Render MP4s from a Remotion composition, not an ffmpeg-only pan/zoom.
   - It is acceptable to use the approved static poster as a base layer when
     the Remotion composition adds frame-driven motion, overlays, emphasis, or
     timing.
   - Render H.264 MP4 at the campaign dimensions, keep file sizes practical,
     and copy only the final MP4s into the app asset folder.
5. Inspect motion graphics.
   - Use `ffprobe` to verify codec, dimensions, and duration.
   - Extract representative frames with `ffmpeg` and inspect a frame contact
     sheet.
   - Confirm the footer/logo, QR code, and main text remain visible during the
     animation.
6. Seed media.
   - Add or update a migration that inserts `outreach_campaign_media` rows.
   - Use `media_kind = 'image'` for PNG/JPG/WebP, `media_kind = 'video'` for
     MP4, and set `display_order = 0` for the static image and `1` for the
     main motion variant.
   - Use stable IDs and `on conflict` updates. If a seed may already have run,
     add a follow-up migration rather than relying only on editing an older
     seed.
7. Verify and commit.
   - Run relevant app tests after code or migration changes.
   - Check `git diff --check`.
   - Commit and push only the intended repo changes, preserving unrelated local
     work.

## Output

Report:

- campaign item names and planned dates covered
- static image paths and dimensions
- motion graphic paths, codec, duration, and file size
- QR/destination URL used
- migration or seed files changed
- verification performed
- remaining approval or visual-review needs

## Guardrails

- Do not publish posts or send emails from this skill.
- Do not create text-only campaign items when the user asked for media.
- Do not claim media is complete without visual inspection.
- Do not use ffmpeg-only animation as the motion graphic source of truth.
- Do not commit temporary Remotion projects, generated review contact sheets,
  QR working files, or task `work/` folders into the app repo.
- Do not mix Women Elevate, AI Ethics, AI Oasis, or other campaign identities
  unless the user explicitly asks for a shared campaign treatment.
- Do not add certificate, endorsement, SDAIA, UNESCO, seat-guarantee, or
  partner-approval claims unless those claims are already approved for the
  specific campaign.
