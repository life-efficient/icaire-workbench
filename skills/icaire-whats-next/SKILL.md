---
name: icaire-whats-next
description: Fetch the authenticated ICAIRE member's open tasks from the remote brain and summarize the next work as a short bullet list. Use when the user asks what is next, wants a quick ICAIRE task list, or wants to decide what to work on before optionally fanning out prompts.
---

# ICAIRE Whats Next

Fetch the current member's ICAIRE tasks from the remote brain and return a
short, decision-ready snapshot of the next work.

This skill is related to `icaire-fanout-tasks`, but it does not produce
copyable handoff prompts by default. It summarizes the next work first, then
offers to fan out prompts if the user wants to start the work.

## Contract

- Use ICAIRE Cortex MCP, not local TODO files.
- Start with `me`. If the authenticated user is not an active member, stop and
  explain that ICAIRE membership must be configured before task lookup works.
- Fetch tasks with `tasks/list` using `assignee: me` and `status: open`; also
  check `blocked` and `waiting` when the user asks for the full picture.
- Prefer slash tool names; use underscore aliases only if needed.
- Output the snapshot in chat. Do not write a file unless explicitly asked.

## Workflow

1. Call `me` and confirm `member.person_slug` exists.
2. Call `tasks/list` with `assignee: me` and `status: open`.
3. If there are few or no open tasks, also call `tasks/list` for `blocked` and
   `waiting` and report that separately.
4. Use the returned title, priority, due date, assignees, source slugs, slug,
   and body to identify the most useful next work.
5. Prefer tasks that are high priority, unblocked, clearly scoped, and assigned
   to the authenticated member.
6. Produce up to 8 bullets, ordered by priority, due date, and task order
   returned by the server.

## Output Requirements

- Start with `What's Next`.
- Each bullet should include the task slug, priority when present, and a
  one-sentence description of the concrete next action.
- Do not format bullets as copyable prompt blocks.
- Do not add generic boilerplate about reading files, preserving local changes,
  or committing code unless the task itself requires it.
- Show `Blocked or waiting` only when applicable.
- Show `Needs clarification` only when tasks are too vague, blocked, waiting,
  unassigned, or too broad to treat as immediate next work.
- Keep clarification bullets succinct; name the task slug and the missing
  decision or context.
- End by asking whether the user wants handoff prompts generated for the ready
  tasks.

If the user agrees to receive prompts, immediately use the `icaire-fanout-tasks`
workflow on the same task scope and filters. Do not ask the user to repeat the
scope.

## Guardrails

- Do not invent tasks if `tasks/list` returns none.
- Do not show other members' tasks when the user asked for their own next work.
- Do not silently fall back to all tasks when `me` cannot resolve.
- Do not treat external people as assignable members.
- Do not mutate tasks while producing the snapshot.
