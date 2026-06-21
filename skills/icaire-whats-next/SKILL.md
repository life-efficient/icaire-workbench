---
name: icaire-whats-next
description: Fetch the authenticated ICAIRE member's open tasks from the remote brain and turn them into copyable work prompts. Use when the user asks what is next, wants their ICAIRE task list, wants kickoff prompts, or wants fanout-style prompts from remote ICAIRE tasks.
---

# ICAIRE Whats Next

Fetch the current member's ICAIRE tasks from the remote brain and return
copyable prompts that can be pasted into fresh agent threads.

## Contract

- Use ICAIRE Cortex MCP, not local TODO files.
- Start with `me`. If the authenticated user is not an active member, stop and
  explain that ICAIRE membership must be configured before task fanout works.
- Fetch tasks with `tasks/list` using `assignee: me` and `status: open`; also
  check `blocked` and `waiting` when the user asks for the full picture.
- Prefer slash tool names; use underscore aliases only if needed.
- Output prompts in chat. Do not write a file unless explicitly asked.

## Workflow

1. Call `me` and confirm `member.person_slug` exists.
2. Call `tasks/list` with `assignee: me` and `status: open`.
3. If there are few or no open tasks, also call `tasks/list` for `blocked` and
   `waiting` and report that separately.
4. For each ready task, read linked `source_slugs` when the task body is too
   thin to produce a good prompt.
5. Produce up to 10 copyable prompts, ordered by priority, due date, and task
   order returned by the server.

## Output Requirements

- Start with `Ready prompts`.
- Each prompt must be a concise fenced text block.
- Each prompt should name the ICAIRE task, relevant source slug(s), expected
  outcome, and ask the next agent to update the remote brain when done.
- Each prompt must tell the worker that before marking the task `done` or
  `archived`, they must either create/link the successor as
  `Next task: tasks/<slug>` or state
  `No successor task needed: <reason>` in the completion timeline.
- Then show `Blocked or waiting` when applicable.
- Then show `Needs clarification` for tasks too vague to hand off.
- Do not add generic boilerplate about reading files, preserving local changes,
  or committing code unless the task itself requires it.

## Guardrails

- Do not invent tasks if `tasks/list` returns none.
- Do not show other members' tasks when the user asked for their own next work.
- Do not silently fall back to all tasks when `me` cannot resolve.
- Do not treat external people as assignable members.
