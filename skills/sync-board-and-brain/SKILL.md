---
name: sync-board-and-brain
description: Reconcile ICAIRE Board tasks and initiatives with the remote ICAIRE brain. Use when a team member asks to sync the board and brain, update the ICAIRE board from recent work, reconcile board tasks with brain tasks, or review board/brain drift.
---

# Sync Board And Brain

Reconcile the ICAIRE Board execution view with the remote ICAIRE brain.

## Contract

- Use ICAIRE-specific skills and automations as the adapter layer. Do not add
  ICAIRE Board logic to BigBrain core.
- Treat the ICAIRE brain as the superset and richer source of context.
- Treat ICAIRE Board as the focused execution view for active Board initiatives.
- Use ICAIRE Cortex MCP for brain reads/writes: `filing_rules`, `me`,
  `members/list`, `tasks/list`, `tasks/create`, `tasks/update`, `read`,
  `create_page`, and `update_page` where available.
- Use ICAIRE Board MCP for board reads/writes. Start with `board_snapshot`; use
  `initiative_*`, `task_*`, and `step_*` tools for reviewed Board writes.
- Start every run with `filing_rules`, `me`, active `members/list`, Board MCP
  health or `initialize`, `tools/list`, and `board_snapshot`.
- Scan recent Codex threads available to this agent runtime, not only the
  current thread. Include only ICAIRE-relevant progress, decisions, blockers,
  open questions, and concrete next actions.
- Do not call Granola from this workflow. Granola ingestion belongs to the
  dedicated ICAIRE Granola automation.
- Use review-then-apply. Present proposed brain and Board changes first, then
  apply only after the user confirms or the invoking automation explicitly
  provides approval.

## Identity And Scope

- Every Board initiative should have a matching ICAIRE brain initiative page.
- Every Board task should have a matching ICAIRE brain task page.
- Store stable cross-system identity in synced brain pages:
  - Board initiative ID or Board task ID
  - Board title
  - linked brain slug
  - last sync timestamp
- Prefer stable IDs over fuzzy title matching. Use title matching only to
  propose possible links for user review.
- Keep Board promotion selective. Push a brain task to the Board only when it
  clearly belongs to an existing Board initiative, is already linked to a Board
  mirror, or the user explicitly accepts it during review.
- Do not push minor unrelated admin tasks, loose meeting follow-ups, personal
  material, commercial/client work, or tasks unrelated to Board initiatives to
  the Board.

## Reconciliation Rules

- Brain context wins for richer details:
  - meeting-derived context
  - acceptance criteria
  - blockers and open questions
  - source links
  - clarifying notes
- Board state wins for execution placement:
  - current Board initiative and milestone
  - column, group, archive state, completion state
  - Board assignee and due date when they are actively maintained there
- If Board and brain conflict ambiguously, surface it in the review step. Do not
  silently choose a side.
- Never delete brain pages. When a Board task is archived or removed, update the
  brain task to `archived` and include:
  `No successor task needed: state mirrored from ICAIRE Board task <id>.`
- Before marking any brain task `done` or `archived`, include either
  `Next task: tasks/<slug>` or `No successor task needed: <reason>`.
- Preserve brain-only notes where possible. When updating task bodies, keep
  Board-generated sync text in a clearly marked section and do not overwrite
  teammate-authored context outside that section.

## Workflow

1. Confirm access:
   - Call ICAIRE MCP `me`; stop if no active ICAIRE member is resolved.
   - Call ICAIRE MCP `filing_rules` and follow the live task and initiative
     filing contract.
   - Call ICAIRE MCP `members/list` with active members.
   - Call Board MCP `initialize`, `tools/list`, and `board_snapshot`.
2. Gather recent teammate context:
   - Use available Codex thread tools to list recent threads.
   - Read only threads that are plausibly ICAIRE-related by title, summary, or
     recent status.
   - Extract confirmed progress, decisions, blockers, and candidate tasks.
   - Skip unrelated personal, commercial, family/admin, deal, client, or
     non-ICAIRE material. Report skipped categories only.
3. Build the current state model:
   - Board initiatives, milestones, profiles, columns, groups, and tasks from
     `board_snapshot`.
   - Brain initiatives and tasks from ICAIRE MCP list/search/read/task tools.
   - Existing Board/brain links from stable IDs recorded in brain pages.
4. Propose brain writes:
   - Missing brain initiative pages for Board initiatives.
   - Missing brain task pages for Board tasks.
   - Brain task updates from Board state and richer recent context.
   - Archive updates for brain mirrors whose Board task was archived or removed.
5. Propose Board writes:
   - New Board tasks only when the brain task belongs to an existing Board
     initiative or is already linked to Board work.
   - Board task updates when brain context makes title, description, steps, due
     date, or assignee materially better.
   - Board initiative updates only for direct initiative metadata changes.
6. Review before applying:
   - Show `Brain writes`, `Board writes`, `Conflicts`, `Skipped`, and
     `Needs approval`.
   - Include IDs/slugs and the reason for each proposed change.
   - Stop after the review unless the user confirms apply.
7. Apply and verify:
   - Use ICAIRE MCP writes for brain pages and tasks.
   - Use Board MCP writes for Board initiatives, tasks, and steps.
   - Verify each changed brain page with `read` or `tasks/list`.
   - Verify each changed Board item with `board_snapshot` or targeted Board MCP
     list/read calls.
   - Record notable sync conflicts, schema issues, or auth issues in `ops/`
     only when they are durable operational information.

## Output

For review-only runs, return:

- `Brain Writes Proposed`
- `Board Writes Proposed`
- `Conflicts`
- `Skipped`
- `Needs Approval`
- `Verification Needed`

For apply runs, return:

- `Brain Updated`
- `Board Updated`
- `Archived Mirrors`
- `Conflicts Left Open`
- `Skipped`
- `Verification`

## Guardrails

- Do not modify BigBrain core for ICAIRE-specific sync behavior.
- Do not create Board tasks for every brain task. The Board stays focused on
  active Board initiatives.
- Do not invent owners, due dates, status, initiative links, or Board placement.
- Do not assign brain tasks to inactive members or arbitrary `people/*` pages.
- Do not claim a sync succeeded until both brain and Board verification have
  run.
- Do not expose or store Board MCP tokens in brain pages, skill files, logs, or
  final reports.
