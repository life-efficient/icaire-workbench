---
name: icaire-fanout-tasks
description: Fetch ICAIRE task pages from the remote brain and turn them into copyable handoff prompts. Use when the user wants ICAIRE task prompts, daily kickoff prompts, one prompt per assigned ICAIRE task, or prompts filtered by task assignee, status, or priority.
---

# ICAIRE Fanout Tasks

Fetch ICAIRE tasks from the remote brain and return copyable prompts that can be
pasted into fresh agent threads.

## Contract

- Use ICAIRE Cortex MCP, not local TODO files.
- Start with `me` when the request is for the authenticated member. If the
  authenticated user is not an active member, stop and explain that ICAIRE
  membership must be configured before task fanout works.
- Fetch tasks with `tasks/list`, using `assignee: me` and `status: open` by
  default for personal fanout.
- Prefer slash tool names; use underscore aliases only if needed.
- Output prompts in chat. Do not write a file unless explicitly asked.

## Workflow

1. Call `me` and confirm `member.person_slug` exists when the request is for
   "my" or assigned-to-me tasks.
2. Call `tasks/list` with filters from the user's request:
   - use `assignee: me` for "my tasks" or "assigned to me"
   - use a specific `people/<slug>` when the user names an assignee
   - use a named priority such as `p0`, `p1`, `p2`, or `p3` when requested
   - use a named status when requested; otherwise use `status: open`
3. Use the returned task title, body, priority, assignees, source slugs, and
   slug to create one prompt per ready task.
4. Read linked `source_slugs` only when the task body is too thin to produce a
   good handoff prompt.
5. Produce up to 10 prompts, ordered by priority, due date, and task order
   returned by the server.

## Output Requirements

- Start with `Ready tasks`.
- Each ready task must be one concise fenced text prompt block that leads with
  the actual task content, using plain language drawn from the task page rather
  than a slug-heavy reference style.
- Each prompt should stand on its own by pulling in the key task details, so a
  reader can tell what they are doing without needing to parse internal file
  references first.
- Each prompt should name relevant source slug(s), the expected outcome, and
  ask the next agent to show the proposed work to the user for approval before
  taking the final action, while still updating the remote ICAIRE brain with
  what happened (for example, timeline updates or page-body changes).
- Each prompt must instruct the worker to finish by asking:
  `Anything you want changed, or should I update this in the brain?`
- Each prompt must end with:
  `Before you start working, check the full task spec in the ICAIRE brain tasks/<slug>.`
- Each prompt must tell the worker that before marking the task `done` or
  `archived`, they must either create/link the successor as
  `Next task: tasks/<slug>` or state
  `No successor task needed: <reason>` in the completion timeline.
- Do not format ready tasks as a numbered list.
- Do not add generic boilerplate about reading files, preserving local changes,
  verification, or commits beyond the required completion handoff.
- Show `Needs more specification` after ready tasks when tasks are too vague to
  hand off cleanly.
- Keep the needs-specification list succinct; name the task slug and the
  unclear task.

If no actionable ICAIRE task pages match the requested filters, say that
directly and do not invent prompts.

## Guardrails

- Treat MCP task data as authoritative for task status and assignees.
- Do not use local TODO files for this skill.
- Do not mutate tasks while fanning them out.
- Do not create prompts for tasks with `status: done` or `status: archived`
  unless the user explicitly asks for those statuses.
- Do not show other members' tasks when the user asked for their own next work.
- Do not silently fall back to all tasks when `me` cannot resolve.
- Do not treat external people as assignable members.
