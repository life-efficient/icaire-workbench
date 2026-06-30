---
name: icaire-whats-next
description: Fetch the authenticated ICAIRE member's open tasks from the remote brain and summarize the next work as a short numbered list. Use when the user asks what is next, wants a quick ICAIRE task list, or wants to decide what to work on before optionally fanning out Codex threads with handoff prompts.
---

# ICAIRE Whats Next

Fetch the current member's ICAIRE tasks from the remote brain and return a
short, decision-ready snapshot of the next work.

This skill is related to `icaire-fanout-tasks`, but it does not create handoff
threads by default. It summarizes the next work first, then offers to fan out
Codex threads if the user wants to start the work.

## Contract

- Use ICAIRE Cortex MCP, not local TODO files.
- Start with `me`. If the authenticated user is not an active member, stop and
  explain that ICAIRE membership must be configured before task lookup works.
- Fetch tasks with `tasks/list` using `assignee: me` and `status: open`; also
  check `blocked` and `waiting` when the user asks for the full picture.
- When task records include `readiness` and `execution_mode`, use them to
  separate immediately actionable tasks, things Codex cannot physically do,
  and tasks needing input.
- Prefer slash tool names; use underscore aliases only if needed.
- Output the snapshot in chat. Do not write a file unless explicitly asked.

## Workflow

1. Call `me` and confirm `member.person_slug` exists.
2. Call `tasks/list` with `assignee: me` and `status: open`.
3. If there are few or no open tasks, also call `tasks/list` for `blocked` and
   `waiting` and report that separately.
4. Use the returned title, priority, due date, assignees, source slugs, slug,
   readiness, and body to identify the most useful next work. Use slugs
   internally for lookup and continuity, but do not normally show them in the
   snapshot output.
5. Prefer tasks that are high priority, unblocked, clearly scoped, and assigned
   to the authenticated member.
6. Treat `readiness` and `execution_mode` as authoritative when present:
   - `readiness: ready` with `execution_mode: agent` or `interactive` means
     the task can appear in the normal next-work list.
   - `readiness: ready` with `execution_mode: user` means the task requires a
     real-world or physical action Codex cannot meaningfully perform. Keep it
     out of the normal next-work list and show it under its own heading.
   - `readiness: underspecified` means the task needs user input before fanout.
   - If `execution_mode` is absent because the remote server has not yet been
     updated, infer conservatively: use `agent` for autonomous implementation
     or research, `interactive` for review/judgement/approval, and `user` only
     for actions Codex cannot physically help with.
   If `readiness` is absent because the remote server has not yet been updated,
   use the task body and open questions to infer a conservative split.
7. Produce up to 8 numbered items, ordered by priority, due date, and task order
   returned by the server.

## Output Requirements

- Start with `What's Next`.
- Show ready `agent` and `interactive` tasks first.
- Format ready `agent` and `interactive` tasks as a numbered list, not bullets.
- Each numbered item should lead with a human-readable task title or action, not the
  task slug. Include priority only when it helps ranking or urgency.
- Do not include task slugs unless the user explicitly asks for paths/slugs or
  two tasks would otherwise be ambiguous.
- Do not format the numbered list as copyable prompt blocks.
- Do not add generic boilerplate about reading files, preserving local changes,
  or committing code unless the task itself requires it.
- Show `Blocked or waiting` only when applicable.
- Only when there are matching ready `execution_mode: user` tasks, append
  exactly:
  `There are a few things I can't physically help with:`
- Under that line, show a numbered list of the user-only tasks. Keep each item
  concise and state the real-world action needed.
- If there are no matching user-only tasks, omit this heading entirely.
- Only when there are matching underspecified or input-needed tasks, append
  exactly:
  `I also need your input on a few tasks:`
- Under that line, show a numbered list of `readiness: underspecified` tasks,
  or conservatively inferred underspecified tasks when readiness is absent. For
  each task, include indented bullet questions.
- If there are no matching underspecified or input-needed tasks, omit this
  heading entirely and do not mention that no such tasks were found.
- Prefer questions from the task page's `## Open Questions` section. If that
  section is absent or incomplete, add a small number of inferred blocking
  questions on the spot.
- Name underspecified tasks by human-readable title or action, not slug, unless
  the user explicitly asks for paths/slugs.
- End by asking whether the user wants Codex threads launched with handoff
  prompts for the ready `agent` and `interactive` tasks.

If the user agrees to launch threads or receive prompts, immediately use the
`icaire-fanout-tasks` workflow on the same task scope and filters. Do not ask
the user to repeat the scope.

## Guardrails

- Do not invent tasks if `tasks/list` returns none.
- Do not show other members' tasks when the user asked for their own next work.
- Do not silently fall back to all tasks when `me` cannot resolve.
- Do not treat external people as assignable members.
- Do not mutate tasks while producing the snapshot.
