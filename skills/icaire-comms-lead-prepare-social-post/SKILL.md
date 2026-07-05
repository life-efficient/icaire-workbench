---
name: icaire-comms-lead-prepare-social-post
description: Prepare a complete ICAIRE social post package, including copy, caption or description text, visual brief or generated asset, QR/link validation, optional motion video version, and seed-ready metadata. Use when the user asks to create, improve, review, generate, or seed one ICAIRE social post for LinkedIn or another marketing channel.
---

# ICAIRE Comms Lead: Prepare Social Post

Prepare one complete ICAIRE social post item, not just copy. A complete item may
be text-only, visual-led, video-led, or a visual post with accompanying caption
and description text.

## Coordinate With Existing Skills

- Use `icaire-comms-lead-draft-social-posts` for initial copy angles, hooks,
  post text, hashtags, and approval notes when copy needs exploration.
- Use `icaire-comms-lead-apply-brand` when visual assets, lockups, colors, or
  design consistency matter.
- Use this skill as the final assembly workflow: choose the best copy, verify
  the link or QR, generate or attach assets, prepare motion variants when
  requested, and produce seed-ready item fields.

## Inputs

Collect or infer:

- programme, initiative, event, or announcement being promoted
- audience, channel, language, timing, and call to action
- registration or destination URL
- whether the item is text-only, image-led, video-led, carousel, or mixed media
- campaign or product design system, if one exists
- database or platform destination, if the user wants it seeded

Query BigBrain or ICAIRE Cortex when ICAIRE facts, partners, programme details,
links, or sensitivities are not fully supplied.

## Workflow

1. Confirm the message frame.
   - Identify reader value, institutional objective, and call to action.
   - Keep ICAIRE language clear and grounded; avoid hype, exaggerated impact
     claims, vague empowerment language, or engagement bait.
2. Draft the social text.
   - Write the post body and a short caption or headline.
   - For visual posts, include an accompanying description text that can sit
     with the image or video in the platform.
   - Include the destination link in the text when useful, even if the visual
     contains a QR code.
3. Prepare the visual direction.
   - Use ICAIRE green `#4A9549` as the default accent unless an approved
     campaign-specific design system overrides it.
   - Do not reuse unrelated campaign identity, logos, palettes, or slogans.
     In particular, do not use Women Elevate branding for general Ethical
     Applied AI content unless the user explicitly asks for that campaign.
   - Include ICAIRE/UNESCO lockups only when appropriate for the format and
     verify they are not distorted or boxed.
4. Validate the link and QR.
   - Use the exact destination URL supplied or discovered from the source.
   - Generate a QR code only after confirming the URL.
   - Decode or inspect generated QR codes before treating assets as ready.
   - Check that the QR code does not collide with text, cards, logos, or edges.
5. Produce media.
   - For static visuals, create the requested social format and visually inspect
     the result.
   - For motion variants, use Remotion. Create or reuse a Remotion composition
     with frame-driven animation, render a still for review, then render the
     final MP4 from the composition.
   - Use ffmpeg only as a support tool for inspection, compression checks, or
     format conversion after the Remotion render. Do not create ICAIRE social
     motion graphics with an ffmpeg-only zoom/fade pipeline.
   - Keep source compositions, assets, and render instructions in this skill
     pack under `assets/remotion/` when the motion graphic should be reusable.
     Do not put Remotion source or motion plans in the ICAIRE Educate app. The
     app should receive rendered MP4s and database migrations only.
   - Keep generated videos practical for social upload: H.264 MP4, common social
     dimensions, and modest file size unless the user requests otherwise.
6. Prepare seed-ready fields when needed.
   - Provide item type, name, platform, status, body text, caption, planned
     publish date, display order, and media records.
   - For ICAIRE Educate outreach, social posts are `social_post` items. Images
     use `media_kind = 'image'`; videos use `media_kind = 'video'`.
   - If assets are bundled with the app instead of privately uploaded, store
     stable app asset paths and ensure the preview route can serve them.
7. Verify.
   - Inspect static images and at least one representative motion frame.
   - Run relevant tests/builds when code, migrations, or app assets changed.

## Output

Return:

- `Post Body`: final platform text
- `Caption`: short caption or headline
- `Visual / Media`: asset paths, media kind, dimensions, duration for video
- `Link / QR`: destination URL and validation note
- `Seed Fields`: campaign item fields and media rows when applicable
- `Verification`: visual checks, tests, build, or remaining review needs

## Guardrails

- Do not publish or send posts automatically.
- Do not invent URLs, partner approvals, handles, participant numbers, dates, or
  programme facts.
- Do not use unrelated campaign identity just because reference images used it.
- Do not treat an image-only post as complete when the user also asked for
  accompanying description text.
- Do not seed database rows without planned dates/order when the post belongs to
  a campaign timeline.
