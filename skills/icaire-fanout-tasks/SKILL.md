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
- When task records include `readiness` and `execution_mode`, generate handoff
  prompts only for `readiness: ready` tasks whose execution mode is `agent` or
  `interactive`.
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
3. Use the returned task title, body, priority, assignees, source slugs,
   readiness, execution mode, and slug to create one prompt per fanout-ready
   task. Use the slug only for the final full-spec reference inside each
   prompt.
4. Read linked `source_slugs` only when the task body is too thin to produce a
   good handoff prompt.
5. Treat `readiness` and `execution_mode` as authoritative when present:
   - Generate autonomous handoff prompts for `readiness: ready` tasks with
     `execution_mode: agent`.
   - Generate guided, step-by-step handoff prompts for `readiness: ready` tasks
     with `execution_mode: interactive`.
   - Do not generate fanout prompts for `execution_mode: user`; list them
     separately as things Codex cannot physically help with.
   - Keep `readiness: underspecified` tasks out of prompt blocks and list them
     separately as needing input.
   - If `execution_mode` is absent because the remote server has not yet been
     updated, infer conservatively: use `agent` for autonomous implementation
     or research, `interactive` for review/judgement/approval, and `user` only
     for actions Codex cannot physically help with.
   If `readiness` is absent because the remote server has not yet been updated,
   infer readiness conservatively from the task body and open questions.
6. Produce up to 10 prompts, ordered by priority, due date, and task order
   returned by the server.

## Output Requirements

- Start with `Ready tasks`.
- Include only ready `agent` and `interactive` tasks: `readiness: ready` when
  present, or conservatively inferred ready tasks when readiness is absent.
- Each ready task must be one concise fenced text prompt block that leads with
  the actual task content, using plain language drawn from the task page rather
  than a slug-heavy reference style.
- Do not use task slugs as prompt headings or lead text.
- The first paragraph must be only the task-specific brief: what to do, what to
  focus on, and the concrete output expected for this task. Do not mix generic
  workflow instructions into this paragraph.
- Put the reusable worker instructions in a separate paragraph after the
  task-specific brief.
- Each prompt should stand on its own by pulling in the key task details, so a
  reader can tell what they are doing without needing to parse internal file
  references first.
- The reusable-instructions paragraph should be concise and use this wording:
  `Show me the result for approval once you finish the task. Once approved, update the ICAIRE brain, marking the task as done or in progress, enriching related pages and their timelines, and noting the successor task if needed.`
- For `execution_mode: interactive` tasks, the prompt must ask Codex to work
  with the user step by step, pause at judgement or approval points, and avoid
  making the final decision for the user. Use this additional sentence before
  the reusable-instructions paragraph:
  `Walk me through this step by step, pausing when you need my judgement, review, preference, or approval.`
- The only task slug that should appear inside a ready prompt is the final
  full-spec reference. Each prompt must end with:
  `Do not start working until you have read the full task spec in the ICAIRE brain tasks/<slug>.`
- Do not format ready tasks as a numbered list.
- Do not add generic boilerplate about reading files, preserving local changes,
  verification, or commits beyond the required completion handoff.
- Show `Things Codex can't physically help with` after ready prompt blocks for
  `execution_mode: user` tasks. Keep the list succinct; name each task by
  human-readable title or action, not slug.
- Show `Needs input before fanout` after ready tasks for
  `readiness: underspecified` tasks, or conservatively inferred underspecified
  tasks when readiness is absent.
- Keep the input-needed list succinct; name each task by human-readable title
  or action, not slug, and include the blocking question(s), preferring the task
  page's `## Open Questions` section when present.

If no actionable ICAIRE task pages match the requested filters, say that
directly and do not invent prompts.

## Guardrails

- Treat MCP task data as authoritative for task status and assignees.
- Do not use local TODO files for this skill.
- Do not mutate tasks while fanning them out.
- Do not create prompts for tasks with `status: done` or `status: archived`
  unless the user explicitly asks for those statuses.
- Do not create prompts for tasks with `readiness: underspecified` when
  readiness is present.
- Do not create prompts for tasks with `execution_mode: user`.
- Do not show other members' tasks when the user asked for their own next work.
- Do not silently fall back to all tasks when `me` cannot resolve.
- Do not treat external people as assignable members.
