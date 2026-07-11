---
name: icaire-educate-create-social-motion-graphic
description: Create or revise animated ICAIRE Educate social campaign media when a social_post needs a motion graphic, video variant, staged reveal, or animated background.
---

# ICAIRE Educate: Create Social Motion Graphic

Create a frame-driven, upload-ready social animation whose essential registration information remains continuously visible.

## Contract Checklist

- Confirm the campaign item and destination URL from ICAIRE Educate MCP.
- Reuse approved ICAIRE branding and the approved static visual direction.
- Keep the programme or event title, approved logos, CTA, and registration QR continuously visible from the opening frame through the final frame.
- Reveal secondary copy and event details gradually.
- Create meaningful background graphics and animate them visibly.
- Render a practical social video, inspect representative frames, verify the QR, and upload only after user approval.
- Do not publish or send the campaign item.

## Motion Hierarchy

Keep still and always visible:

- programme or event title;
- approved ICAIRE and partner lockups required by the campaign;
- CTA label;
- registration QR code and its complete quiet zone;
- any identity element whose movement would reduce recognition or trust.

May reveal or move:

- supporting description;
- date, time, venue, and value points;
- dividers, highlights, workflow cards, node networks, orbit lines, dot grids, signal paths, and other decorative subelements;
- CTA reinforcement, provided the primary CTA remains visible.

Background graphics must be intentionally designed, not empty filler. Animate them with perceptible but subordinate movement such as pulses, travelling signals, drift, sequential waves, orbiting markers, or layered parallax. Check the result at normal playback size: movement that is technically present but not visually apparent does not satisfy the contract.

## Workflow

1. Read the live campaign item:
   - fetch its copy, platform, media, campaign context, and confirmed destination URL through ICAIRE Educate MCP;
   - identify required logos and factual claims from approved sources;
   - stop if the CTA target or required brand asset is unconfirmed;
   - Anti-patterns: inventing a URL, guessing a social handle, inventing co-branding, starting from stale local copy
2. Define the frame-one hierarchy:
   - place the title, required logos, CTA, and QR in stable positions;
   - give the QR uniform quiet-zone padding and preserve scannability throughout;
   - reserve clear regions for staged copy and animated background graphics;
   - Anti-patterns: delaying the QR, moving the title, animating logos, cropping the quiet zone, filling every blank area
3. Design the animation system:
   - use Remotion or an equivalent frame-driven renderer;
   - stage supporting copy and details in a readable sequence;
   - create campaign-appropriate background graphics and animate them with clearly perceptible, restrained motion;
   - keep decorative movement behind the information hierarchy;
   - Anti-patterns: looping a still, ffmpeg-only zooms or fades, imperceptible motion, random decoration, moving every element
4. Render an approval asset:
   - use practical social dimensions and H.264 MP4 or WebM when supported;
   - preserve enough quality for logos, small text, and QR edges;
   - keep temporary frame workspaces outside the repository;
   - Anti-patterns: committing temporary frames, using an unverified codec, hiding corruption behind a successful exit code
5. Inspect the render:
   - inspect the opening, each reveal transition, a mid-animation frame, and the final hold;
   - confirm the title, logos, CTA, and complete QR remain visible in every inspected frame;
   - confirm background movement is obvious at normal playback size and subordinate to the message;
   - decode or otherwise verify the QR target and inspect the full video stream for corruption;
   - Anti-patterns: inspecting only the poster frame, trusting metadata alone, accepting intermittent frame corruption, calling subtle static-looking motion complete
6. Collect approval and upload:
   - show the user the local motion asset and concise inspection result;
   - upload through ICAIRE Educate MCP only after explicit approval;
   - remove only the superseded media for the reviewed item, then read the item back and verify the approved media metadata;
   - do not publish or send anything;
   - Anti-patterns: uploading before approval, batch-changing unreviewed posts, leaving duplicate media, skipping MCP read-back, publishing

## Anti-Patterns

- Turning a static image into a nominal video without frame-driven changes.
- Hiding or moving the title, logos, CTA, or QR during the animation.
- Leaving large background areas empty when graphic motifs would support the concept.
- Adding background graphics but leaving them static.
- Using motion so subtle that a normal viewer cannot perceive it.
- Animating identity and registration elements merely to make everything move.
- Treating a successful render command as proof that every frame is intact.

## Output

Report:

- video path, dimensions, duration, codec, and file size;
- confirmed CTA URL and QR verification;
- what remained continuously visible;
- what revealed or moved, including the animated background system;
- representative-frame and full-stream inspection results;
- upload status and ICAIRE Educate MCP read-back status.
