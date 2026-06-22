---
name: icaire-plan-standup
description: Prepare a concise ICAIRE standup run-through from the authenticated member's recent completed work, active tasks, blockers, and follow-up context. Use when the user asks what they achieved in the last 24 hours, wants to plan a standup update, needs a daily progress rundown, or asks what to say in a check-in.
---

# ICAIRE Plan Standup

Prepare a short, evidence-backed standup run-through for the current ICAIRE
member, focused on what they achieved in the last 24 hours and what they should
mention next.

## Contract

- Use ICAIRE Cortex MCP, not local TODO files.
- Start with `me`. If the authenticated user is not an active member, stop and
  explain that ICAIRE membership must be configured before standup planning
  works.
- Treat the default window as the last 24 hours from the current local time
  unless the user gives a different window.
- Fetch tasks with `tasks/list` using `assignee: me`.
- Check `done`, `open`, `waiting`, and `blocked`.
- Prefer slash tool names; use underscore aliases only if needed.
- Output the run-through in chat. Do not write a file unless explicitly asked.
- Do not create, close, update, or reassign tasks unless explicitly asked.

## Workflow

1. Call `me` and confirm `member.person_slug` exists.
2. Determine the reporting window:
   - default: last 24 hours
   - if the user says "today", use the current local calendar day
   - if the user gives a date range, use that exact range
3. Call `tasks/list` with `assignee: me` and `status: done`.
4. Filter completed work to the reporting window when task timestamps, timeline
   entries, or completion notes make that possible.
5. Call `tasks/list` for `assignee: me` and each active status:
   - `open`
   - `waiting`
   - `blocked`
6. Read linked `source_slugs` only when a task title/body is too thin to explain
   what was achieved or why it matters.
7. Build a standup run-through that separates confirmed achievements from
   possible mentions.

## Output Requirements

- Start with `Standup run-through`.
- Include the reporting window as an absolute time range when known.
- Use these sections:
  - `Achievements`: completed items from the reporting window, with task slug
    and why each matters.
  - `Possible mentions`: relevant work that may belong in the update but lacks
    enough timestamp evidence to confirm it happened inside the window.
  - `Blockers or waiting`: blocked/waiting items and the visible reason.
  - `Today`: the top 1-3 next active tasks to mention as planned focus.
  - `Suggested script`: 3-6 concise bullets the user can run through aloud.
- Keep the output practical and short enough for a real standup.
- If there are no confirmed achievements, say that directly and surface the
  nearest relevant progress or active focus without pretending it was completed.

## Guardrails

- Do not invent achievements from open tasks.
- Do not include other members' work unless it is clearly tied to the user's
  task or the user asks for a team standup.
- Do not silently fall back to all tasks when `me` cannot resolve.
- Do not overstate uncertain timing; put it under `Possible mentions`.
- Do not treat external people as assignable members.
