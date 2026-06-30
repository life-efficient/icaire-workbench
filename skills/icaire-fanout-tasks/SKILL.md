---
name: icaire-fanout-tasks
description: Fetch ICAIRE task pages from the remote brain and fan them out into separate Codex threads using handoff prompts. Use when the user wants ICAIRE task threads, daily kickoff threads, one thread per assigned ICAIRE task, or prompts filtered by task assignee, status, or priority.
---

# ICAIRE Fanout Tasks

Fetch ICAIRE tasks from the remote brain and create fresh Codex threads with
self-contained handoff prompts.

By default, create one new Codex thread per fanout-ready task when the Codex app
thread tools are available. The generated worker prompt remains the same kind
of self-contained prompt this skill previously returned in chat; the difference
is that the prompt is passed directly to `codex_app.create_thread`. Only return
copyable prompts instead of creating threads when the user explicitly asks for
prompts only, or when live thread creation is unavailable after targeted tool
discovery.

## Contract

- Use ICAIRE Cortex MCP, not local TODO files.
- Start with `me` when the request is for the authenticated member. If the
  authenticated user is not an active member, stop and explain that ICAIRE
  membership must be configured before task fanout works.
- Fetch tasks with `tasks/list`, using `assignee: me` and `status: open` by
  default for personal fanout.
- When task records include `readiness` and `execution_mode`, use them as
  handoff hints, then read the task body before generating prompts.
- Prefer slash tool names; use underscore aliases only if needed.
- Discover and use `codex_app.create_thread` for live fanout when available.
- Output launched thread IDs or links in chat. Do not write a file unless
  explicitly asked.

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
   task. The prompt itself must contain the task context needed to begin; do
   not make the worker fetch or read the task page before starting.
4. Read linked `source_slugs` only when the task body is too thin to produce a
   good handoff prompt.
5. Treat `readiness` and `execution_mode` as useful hints, then read the task
   body. If `## Open Questions` contains substantive questions, keep the task
   out of worker prompt blocks and list it as needing input, unless the task is
   clearly an interactive guided session whose purpose is to answer those
   questions with the user.
6. Classify the remaining tasks with `readiness` and `execution_mode`:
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
7. Produce up to 10 prompts, ordered by priority, due date, and task order
   returned by the server.
8. Discover the Codex thread tools before concluding live fanout is unavailable:
   - Call `tool_search` for `create_thread`.
   - Use `codex_app.list_projects` when available to choose an appropriate
     target for each worker thread.
   - Use `codex_app.create_thread` for each ready task, passing the generated
     handoff prompt as the new thread's initial prompt.
   - Use a repo project target with a local or worktree environment when the
     task clearly belongs to a known local project.
   - Use `target: { "type": "projectless" }` for general ICAIRE work or tasks
     that do not clearly belong to one code repository.
   - Preserve returned thread IDs or links so they can be reported.

## Output Requirements

- When live thread creation succeeds, start with `Launched ICAIRE task threads`.
- When the user asks for prompts only, or live thread creation is unavailable,
  start with `Ready tasks`.
- Include only ready `agent` and `interactive` tasks after the open-questions
  override above: `readiness: ready` when present, or conservatively inferred
  ready tasks when readiness is absent.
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
  references first or find the task in the brain before beginning.
- The reusable-instructions paragraph should be concise and use this wording:
  `Show me the result for approval once you finish the task. Once approved, update the ICAIRE brain, marking the task as done or in progress, enriching related pages and their timelines, and noting the successor task if needed.`
- For `execution_mode: interactive` tasks, the prompt must ask Codex to work
  with the user step by step, pause at judgement or approval points, and avoid
  making the final decision for the user. Prepend this sentence before the
  task-specific brief:
  `I need to get this done, and I want you to walk me through it step by step.`
  Also keep the guided-session instruction before the reusable-instructions
  paragraph:
  `Walk me through this step by step, pausing when you need my judgement, review, preference, or approval.`
- Include the source task slug only as a compact completion/update reference,
  for example `Source task: tasks/<slug>`. Do not instruct the worker to read,
  open, find, or fetch the task from the brain before starting.
- Do not format ready tasks as a numbered list.
- Do not add generic boilerplate about reading files, preserving local changes,
  verification, or commits beyond the required completion handoff.
- When live thread creation succeeds, do not print the full worker prompts by
  default. Instead, show a concise launched-thread list with each task title,
  execution mode, and returned thread ID or link.
- When the user explicitly asks for copyable prompts only, or live thread
  creation is unavailable, print the prompt blocks instead of thread IDs.
- Show `Things Codex can't physically help with` after ready prompt blocks for
  `execution_mode: user` tasks. Keep the list succinct; name each task by
  human-readable title or action, not slug.
- Show `Needs input before fanout` after ready tasks for input-needed tasks,
  `readiness: underspecified` tasks, or conservatively inferred underspecified
  tasks when readiness is absent.
- Keep the input-needed list succinct; name each task by human-readable title
  or action, not slug, and include the blocking question(s), preferring the task
  page's `## Open Questions` section when present.

If no actionable ICAIRE task pages match the requested filters, say that
directly and do not invent prompts.

If live thread creation is unavailable after targeted `create_thread`
discovery, output exactly:

`Parallel execution unavailable here.`

Then provide the shortest useful set of copyable worker prompts.

## Guardrails

- Treat MCP task data as authoritative for task status and assignees.
- Do not use local TODO files for this skill.
- Do not mutate tasks while fanning them out.
- Creating Codex threads is allowed by this skill; mutating ICAIRE task pages
  is not.
- Do not create prompts for tasks with `status: done` or `status: archived`
  unless the user explicitly asks for those statuses.
- Do not create prompts for input-needed tasks or tasks with
  `readiness: underspecified` when readiness is present.
- Do not create prompts for tasks with `execution_mode: user`.
- Do not show other members' tasks when the user asked for their own next work.
- Do not silently fall back to all tasks when `me` cannot resolve.
- Do not treat external people as assignable members.
- Do not claim fanout ran unless `codex_app.create_thread` succeeded for the
  relevant workers.
