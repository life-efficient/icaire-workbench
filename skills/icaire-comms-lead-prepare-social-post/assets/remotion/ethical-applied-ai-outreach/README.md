# Ethical Applied AI Outreach Motion Graphics

This Remotion package is the ICAIRE-owned source for the Ethical Applied AI
outreach motion graphics used by ICAIRE Educate.

The ICAIRE Educate app should only receive rendered MP4 outputs and database
migrations that reference those files. Remotion source, motion plans, QR inputs,
and regeneration instructions live here in the ICAIRE skills pack.

## Render

Install dependencies in this folder, then render the four compositions:

```bash
npm install
npx remotion render src/index.ts IcaireOutreachPracticalSkills /Users/hq/projects/ICAIRE/icaire-educate/public/assets/outreach/ethical-applied-ai-practical-skills-studio.mp4 --codec=h264 --crf=20 --pixel-format=yuv420p
npx remotion render src/index.ts IcaireOutreachRealWork /Users/hq/projects/ICAIRE/icaire-educate/public/assets/outreach/ethical-applied-ai-real-work-studio.mp4 --codec=h264 --crf=20 --pixel-format=yuv420p
npx remotion render src/index.ts IcaireOutreachFramework /Users/hq/projects/ICAIRE/icaire-educate/public/assets/outreach/ethical-applied-ai-framework-studio.mp4 --codec=h264 --crf=20 --pixel-format=yuv420p
npx remotion render src/index.ts IcaireOutreachRegister /Users/hq/projects/ICAIRE/icaire-educate/public/assets/outreach/ethical-applied-ai-register-studio.mp4 --codec=h264 --crf=20 --pixel-format=yuv420p
```

## Verify

Render at least one still before exporting all videos:

```bash
npx remotion still src/index.ts IcaireOutreachPracticalSkills /tmp/icaire-outreach-practical-still.png --frame=174 --scale=0.35
```

After rendering, inspect contact sheets or representative frames and run the
ICAIRE Educate outreach tests/build before committing the app assets.
