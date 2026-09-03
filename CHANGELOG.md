# Changelog

This repo is moving toward release-based updates for ICAIRE agents.

Each release entry should include an `Agent update actions` section. Update
agents must read and apply those actions after pulling the release.

## Unreleased

## v0.1.21 - 2026-09-03

### Fixed

- Updated `INSTALL_FOR_AGENTS.md` so the setup agent automatically installs a
  missing GitHub CLI, and Git where needed, before obtaining the workbench.
  Routine setup-tool installation no longer pauses for a teammate's textual
  confirmation.

### Agent update actions

- Pull this release and let the setup agent run the automatic `git` and `gh`
  checks in `INSTALL_FOR_AGENTS.md` when the workbench checkout needs to be
  obtained.
- Continue to require only the expected operating-system elevation prompt or
  browser authentication. Do not ask the teammate to install or operate the
  GitHub CLI, BigBrain CLI, or a local brain runtime.

### Verification

- `python3 tests/check_skills.py`
- `python3 -m unittest discover -s tests -p '*.py'`

## v0.1.20 - 2026-09-03

### Changed

- Reworked `INSTALL_FOR_AGENTS.md` around ICAIRE Cortex as the hosted remote
  brain. The setup no longer treats a local BigBrain CLI, local brain runtime,
  or Everyday-Skills as an ICAIRE prerequisite.
- Added `scripts/install_icaire_skills.py`, a catalog-driven installer that
  installs general-purpose skills by default and only adds explicitly selected
  role-specific sections.
- Updated team onboarding and the skill catalog to match role-specific skills
  from `README.md`, request confirmation, and install only confirmed sections.

### Fixed

- Removed the stale engagement-review row from the public catalog.
- Decoupled `icaire-whats-next` contract tests from a machine-specific local
  BigBrain checkout.

### Agent update actions

- Pull this release and run
  `python3 scripts/install_icaire_skills.py --runtime codex` for Codex, or use
  `--runtime claude` for Claude Code.
- Run team onboarding after ICAIRE Cortex MCP verification. Show the member the
  matched README role sections and install only the sections they explicitly
  confirm with `scripts/install_icaire_skills.py` or `icaire-skill-catalog`.
- Do not install, configure, or invoke a BigBrain CLI or local ICAIRE brain.
  ICAIRE pages and tasks are accessed through the authenticated ICAIRE Cortex
  MCP.

### Verification

- `python3 tests/check_skills.py`
- `python3 -m unittest tests.test_install_guide`
- `python3 -m unittest tests.test_install_icaire_skills`
- `python3 -m unittest tests.test_whats_next_skill_sync`

## v0.1.19 - 2026-08-23

### Added

- Added `icaire-comms-lead-plan-social-content`, a wrapper workflow that runs
  the recent-update public-facing filter and audience-ranked social planning
  before handing off a source-grounded weekly batch.
- Added `icaire-comms-lead-produce-social-content-batch`, which drafts the
  selected posts and standardizes the weekly XLSX, boxed PDF review, visuals,
  README, and ZIP package.
- Added `scripts/package_social_content_batch.py` and contract tests for the
  weekly social-content packaging workflow.

### Changed

- Retired the repo-owned `icaire-ingest-granola` scheduler. Granola discovery
  now belongs to the single machine-wide BigBrain router; ICAIRE continues to
  own its destination profile, filing rules, and meeting-ingest policy.
- Extended the Comms skill catalog with the source-first social planning and
  standardized batch-production workflows.

### Agent update actions

- Pull this release and refresh the installed ICAIRE skill symlinks so
  `icaire-comms-lead-plan-social-content` and
  `icaire-comms-lead-produce-social-content-batch` are available.
- Install or refresh `scripts/package_social_content_batch.py` with the
  workbench checkout and use it to create the weekly ZIP after the XLSX, PDF,
  README, and visual assets have been inspected.
- For weekly social production, run the planning wrapper first, require its
  source-grounded handoff, then run the batch-production skill. Keep the final
  output at review status until the relevant pillar leaders approve it.
- Remove the active `icaire-ingest-granola` automation and keep any rollback
  copy outside the live Codex automation root. Do not restore it during future
  workbench updates.

### Verification

- `python3 tests/check_skills.py`
- `python3 -m unittest discover -s skills/icaire-comms-lead-plan-social-content/tests -p 'test_*.py'`
- `python3 -m unittest discover -s skills/icaire-comms-lead-produce-social-content-batch/tests -p 'test_*.py'`
- `python3 -m unittest tests.test_social_content_batch_packaging`

## v0.1.18 - 2026-07-30

### Changed

- Simplified `sync-board-and-brain` reviews to exactly three user-facing
  sections: brain update suggestions, Board update suggestions, and questions,
  with bullet points under each.
- Removed separate conflict, skipped-item, approval, and verification headings
  from the review output. User-actionable ambiguities are now phrased as direct
  questions.
- Aligned the packaged daily sync automation and README catalog with the new
  review format.

### Agent update actions

- Pull this release and refresh the installed `sync-board-and-brain` skill
  symlink.
- Replace the active `sync-board-and-brain` automation with the packaged
  template so scheduled reviews use the new three-heading format.

### Verification

- `python3 tests/check_skills.py`
- `python3 -m unittest tests.test_sync_board_and_brain_output`

## v0.1.17 - 2026-07-20

### Fixed

- Restored Codex as the recommended, first-class ICAIRE workbench runtime while
  retaining Claude Code as a separately documented supported alternative.
- Added prominent Claude Code warnings for manual MCP registration, its
  separate `~/.claude/skills` directory, and the additional native-Windows Git
  Bash setup.
- Replaced the Claude-only install regression test with dual-runtime checks
  that protect the Codex recommendation and the required Claude caveats.

### Agent update actions

- Pull this release before running a new ICAIRE workbench installation and use
  the Codex path by default unless the user explicitly chooses Claude Code.
- For Codex, install skills under `${CODEX_HOME:-~/.codex}/skills` and let
  Codex register, authenticate, and verify the ICAIRE Cortex MCP server.
- For Claude Code, install skills separately under `~/.claude/skills` and tell
  the user that MCP registration and authentication require the explicitly
  marked manual steps; on native Windows, also apply the Git Bash warning.

### Verification

- `python3 -m unittest tests.test_install_guide`
- `python3 tests/check_skills.py`

## v0.1.16 - 2026-07-17

### Changed

- Updated `icaire-learn-reply-to-forum-posts` so its default queue excludes
  instructor, administrator, and OAuth-resolved active-identity prompts while
  retaining learner threads that have only peer replies.
- Clarified that staff-authored prompts are included only for explicit
  engagement, moderation, or staff-prompt review requests, reducing unnecessary
  retrieval and drafting work.

### Agent update actions

- Pull this release and refresh installed ICAIRE skill symlinks so
  `icaire-learn-reply-to-forum-posts` uses the learner-only default queue.
- When retrieving unanswered discussions, exclude staff-authored top-level
  prompts using explicit author roles and OAuth-resolved identity; do not infer
  staff identity from names or writing style.
- Keep learner-authored threads queued until an instructor or administrator has
  replied, even when another learner has already responded.

### Verification

- `python3 tests/check_skills.py`

## v0.1.15 - 2026-07-17

### Added

- Added `icaire-learn-reply-to-forum-posts`, an ICAIRE Educate MCP-backed
  workflow for retrieving learner discussion threads, drafting batches of
  varied instructor responses, obtaining exact human approval, and sending
  only approved replies with post-send verification.

### Agent update actions

- Pull this release and refresh installed ICAIRE skill symlinks so
  `icaire-learn-reply-to-forum-posts` is available to Abdullah and other
  ICAIRE agents.
- Ensure the ICAIRE Educate MCP is connected through OAuth and exposes
  `list_cohorts`, `list_cohort_forum_posts`, and
  `reply_to_cohort_forum_post` for identity-resolved forum work.
- Keep the human approval gate: review the complete reply batch and send only
  the exact drafts explicitly approved by the user.

### Verification

- `python3 tests/check_skills.py`

## v0.1.14 - 2026-07-15

### Added

- Added `icaire-educate-publish-zoom-recording` as a guarded recovery workflow
  for finding the correct Zoom recording, publishing it without learner
  authentication or on-demand registration, and attaching it to the matching
  ICAIRE Educate live session.

### Agent update actions

- Pull this release and refresh installed ICAIRE skill symlinks so
  `icaire-educate-publish-zoom-recording` is available.
- Ensure the Zoom MCP is configured for recording discovery and the ICAIRE
  Educate MCP exposes the protected `publish_zoom_recording` operation.

### Verification

- `python3 tests/check_skills.py`
- `python3 /Users/hq/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/icaire-educate-publish-zoom-recording`

## v0.1.13 - 2026-07-12

### Changed

- Updated `icaire-educate-review-social-posts` to display every media attachment
  for each reviewed post, including both static images and playable motion
  graphics, instead of selecting only one representative asset.
- Added explicit media labels and missing-media reporting so agents identify
  unavailable static or motion assets without hiding the remaining visuals.

### Agent update actions

- Pull this release and refresh installed ICAIRE skill symlinks so
  `icaire-educate-review-social-posts` uses the complete-media review contract.
- When reviewing an ICAIRE Educate social post, show every attached asset and
  verify both the static image and motion graphic are present when expected.

### Verification

- `python3 tests/check_skills.py`

## v0.1.12 - 2026-07-09

### Changed

- Added `icaire-educate-review-social-posts` for step-by-step human review of
  current ICAIRE Educate `social_post` campaign items, showing each post and
  media before collecting approval or feedback.

### Agent update actions

- Refresh installed ICAIRE skill symlinks so the new
  `icaire-educate-review-social-posts` Comms skill is available.

### Verification

- `python3 tests/check_skills.py`

## v0.1.11 - 2026-07-09

### Changed

- Added an ICAIRE Educate campaign skill pack under `Comms` for MCP-backed
  programme campaign creation, first-party emails, third-party partner emails,
  partner discovery, social posts, static infographics, and motion graphics.
- Replaced the older generic social post campaign/media skills with
  Educate-specific skills that use the ICAIRE Educate MCP as the default
  campaign, campaign-item, and media write path instead of SQL seed migrations.
- Updated Educate campaign skill agent display names to use the `Comms:`
  department prefix.

### Agent update actions

- Pull this release and refresh installed ICAIRE skill symlinks so the removed
  `icaire-comms-lead-prepare-social-post`,
  `icaire-comms-lead-prepare-social-post-campaign`, and
  `icaire-comms-lead-produce-social-media` skills disappear.
- Install or refresh the new Comms / ICAIRE Educate skills:
  `icaire-educate-create-programme-campaign`,
  `icaire-educate-create-campaign-email`,
  `icaire-educate-create-first-party-email`,
  `icaire-educate-create-third-party-email`,
  `icaire-educate-find-campaign-partners`,
  `icaire-educate-create-social-post`,
  `icaire-educate-create-social-infographic`, and
  `icaire-educate-create-social-motion-graphic`.
- Verify Educate campaign work uses the ICAIRE Educate MCP write/read-back path
  before falling back to migrations or manual SQL.

### Verification

- `python3 tests/check_skills.py`
- `python3 tests/test_whats_next_skill_sync.py`
- `python3 tests/test_reportify_pdf.py` with optional PDF dependency skips

## v0.1.10 - 2026-07-07

### Changed

- `icaire-fanout-tasks` now mirrors the BigBrain fanout scope contract: it
  resolves the currently discussed task scope first, avoids broad queue fanout
  unless explicitly requested, and launches Codex threads by default when
  `codex_app.create_thread` is available.
- `icaire-fanout-tasks` now treats copyable prompt blocks as a fallback only
  when explicitly requested or when live thread creation is unavailable after
  targeted tool discovery.
- The `ICAIRE: Fanout Tasks` agent metadata now advertises thread launch as
  the default behavior instead of prompt-only output.

### Agent update actions

- Pull this release and refresh installed ICAIRE skill symlinks, especially
  `icaire-fanout-tasks`.
- Verify `$icaire-fanout-tasks` resolves current-conversation task scope before
  listing broad ICAIRE task queues.
- Verify fanout attempts `codex_app.create_thread` before falling back to
  copyable prompts.

### Verification

- `python3 tests/check_skills.py`

## v0.1.9 - 2026-07-06

### Changed

- `tests/check_skills.py` now supports `--active-install` to verify selected
  ICAIRE skills resolve from `${CODEX_HOME:-~/.codex}/skills` back into this
  checkout and packaged automation files under
  `${CODEX_HOME:-~/.codex}/automations` match the repo templates.
- `icaire-check-update` now requires active-install validation before reporting
  success, so the update check cannot pass by validating repo template files
  only.
- `icaire-whats-next` now makes the follow-up contract explicit: when the user
  answers input-needed questions or adds context after a snapshot, that input
  is for clarifying or enriching the task record, not permission to start
  executing the task in the same thread.

### Agent update actions

- After pulling this change, refresh installed ICAIRE skill symlinks and
  packaged automations.
- Keep execution in separate fanout threads or explicit execution requests; do
  not work on tasks in the same thread just because the user answered
  `What's Next` clarification questions.
- Run `python3 tests/check_skills.py --active-install` before reporting update
  success.

### Verification

- `python3 tests/check_skills.py`
- `python3 -m unittest tests/test_whats_next_skill_sync.py`
- `python3 tests/check_skills.py --active-install` with a temporary Codex home
  populated from this checkout.

## v0.1.8 - 2026-06-30

### Changed

- `icaire-fanout-tasks` now launches separate Codex threads with
  self-contained ICAIRE task handoff prompts by default when
  `codex_app.create_thread` is available, instead of only returning copyable
  prompt blocks.
- `icaire-fanout-tasks` keeps the previous ICAIRE worker prompt structure as
  the prompt passed into each new thread, and prepends interactive tasks with:
  `I need to get this done, and I want you to walk me through it step by step.`
- `icaire-whats-next` now offers to launch Codex threads with handoff prompts
  when the user wants to fan out ready `agent` or `interactive` ICAIRE tasks.

### Agent update actions

- Pull this release and refresh installed ICAIRE skill symlinks, especially
  `icaire-whats-next` and `icaire-fanout-tasks`.
- Verify `icaire-fanout-tasks` discovers `codex_app.create_thread` before
  falling back to copyable prompts.
- Continue using BigBrain `v0.8.1` or later for hosted ICAIRE Cortex
  deployments so the BigBrain and ICAIRE fanout skills share the same thread
  launch behavior.
- Run `python3 tests/check_skills.py`.

### Verification

- `python3 tests/check_skills.py`

## v0.1.7 - 2026-07-01

### Changed

- `icaire-whats-next` now follows the BigBrain task `execution_mode` schema:
  ready `agent` and `interactive` tasks appear in the main numbered next-work
  list, ready `user` tasks appear under
  `There are a few things I can't physically help with:`, and underspecified
  tasks appear under `I also need your input on a few tasks:` only when such
  tasks exist.
- `icaire-fanout-tasks` now fans out ready `agent` and `interactive` tasks,
  excludes `user` tasks from prompt blocks, and creates guided step-by-step
  prompts for `interactive` tasks.
- ICAIRE task skill default prompts now mention `execution_mode` handling so
  newly installed agents follow the same task split as BigBrain `v0.8.0`.

### Agent update actions

- Pull this release and refresh installed ICAIRE skill symlinks, especially
  `icaire-whats-next` and `icaire-fanout-tasks`.
- Verify ICAIRE Cortex `tasks/list` returns `execution_mode` values before
  relying on the task split.
- Use BigBrain `v0.8.0` or later for hosted ICAIRE Cortex deployments so task
  records include `execution_mode`.
- Treat missing `execution_mode` as backward-compatible, but classify tasks
  conservatively: `agent` for autonomous work, `interactive` for judgement or
  review, and `user` only for actions Codex cannot physically help with.

### Verification

- `python3 tests/check_skills.py`

## v0.1.6 - 2026-06-29

### Changed

- `icaire-whats-next` now formats the ready task snapshot as a numbered list
  instead of bullets.

### Agent update actions

- Refresh installed ICAIRE skill symlinks after pulling this release,
  especially `icaire-whats-next`.

### Verification

- `python3 tests/check_skills.py`

## v0.1.5 - 2026-06-28

### Changed

- Renamed the Abdulaziz-specific skill IDs from v0.1.4 into functional skill
  IDs:
  `icaire-translate`,
  `icaire-secretarial-formalize-arabic`,
  `icaire-secretarial-draft-speaker-notes`,
  `icaire-secretarial-make-speech`, and
  `icaire-secretarial-add-signature`.
- Moved `icaire-translate` into the general-purpose catalog under
  `Language / Documents`.
- Moved formal Arabic polishing, speaker notes, speech drafting, and signature
  insertion into the role-specific `Secretarial` catalog section.

### Agent update actions

- Refresh installed ICAIRE skill symlinks after pulling this release.
- Remove stale repo-owned symlinks for `icaire-abdulaziz-translate`,
  `icaire-abdulaziz-formalize-arabic`,
  `icaire-abdulaziz-draft-speaker-notes`,
  `icaire-abdulaziz-make-speech`, and
  `icaire-abdulaziz-add-signature`; no backward-compatible aliases are
  required.
- Use `$icaire-translate` for general English-Arabic and Arabic-English
  translation work.
- To install the role-specific secretarial skills, run the role-specific install
  pass with `ICAIRE_ROLE_SECTIONS="Secretarial"`.
- Do not store signature assets in the ICAIRE brain; keep
  `icaire-secretarial-add-signature` pointed at approved local assets or
  approved secure storage only.

## v0.1.4 - 2026-06-28

### Added

- Added the Abdulaziz / Government Workflow role-specific skill pack:
  `icaire-abdulaziz-translate`,
  `icaire-abdulaziz-formalize-arabic`,
  `icaire-abdulaziz-draft-speaker-notes`,
  `icaire-abdulaziz-make-speech`, and
  `icaire-abdulaziz-add-signature`.
- Added catalog coverage for the new role-specific pack so installers can
  select the exact README section `Abdulaziz / Government Workflow`.

### Agent update actions

- Refresh installed ICAIRE skill symlinks after pulling this release.
- To install the Abdulaziz-facing pack, run the role-specific install pass with
  `ICAIRE_ROLE_SECTIONS="Abdulaziz / Government Workflow"`.
- Do not store signature assets in the ICAIRE brain; keep
  `icaire-abdulaziz-add-signature` pointed at approved local assets or approved
  secure storage only.
- Treat Arabic output from `icaire-abdulaziz-translate`,
  `icaire-abdulaziz-formalize-arabic`, and
  `icaire-abdulaziz-make-speech` as review-ready draft material until a human
  reviewer approves it for official use.

## v0.1.3 - 2026-06-28

### Changed

- Renamed the general-purpose report and deck skills to `icaire-reportify` and
  `icaire-deckify`, with Codex display names `ICAIRE: Reportify` and
  `ICAIRE: Deckify`.
- Generalized the report and deck skill contracts so they are not tied to
  programme-lead or comms-lead roles.

### Agent update actions

- Refresh installed ICAIRE skill symlinks so `icaire-reportify` and
  `icaire-deckify` become available.
- Remove stale repo-owned symlinks for `icaire-programme-lead-prepare-report`
  and `icaire-comms-lead-build-deck`; no backward-compatible aliases are
  required.
- Update saved prompts that call `$icaire-programme-lead-prepare-report` or
  `$icaire-comms-lead-build-deck` to use `$icaire-reportify` or
  `$icaire-deckify`.

## v0.1.2 - 2026-06-28

### Added

- Added `icaire-team-onboarding` as a general-purpose ICAIRE skill for
  post-install teammate onboarding, profile updates, and first-task capture.
- Added `sync-board-and-brain` as a general-purpose ICAIRE skill and automation
  for review-first reconciliation between ICAIRE Board, the remote ICAIRE brain,
  and recent ICAIRE-relevant Codex threads.

### Changed

- Changed the install flow so role-specific skill selection happens after MCP
  verification and `icaire-team-onboarding`, using onboarding answers instead of
  an early duplicate sector/role prompt.
- Reordered packaged morning automations so `icaire-share-updates` writes recent
  ICAIRE context to the brain before Granola ingestion, Board/brain sync, and
  standup preparation run.

### Agent update actions

- Refresh installed ICAIRE skill symlinks so `icaire-team-onboarding` becomes
  available.
- During new installs, run `icaire-team-onboarding` after ICAIRE Cortex MCP
  verification and before selecting role-specific skills.
- Install or refresh the `sync-board-and-brain` skill and automation.
- Confirm the ICAIRE Board MCP deployment exposes `board_snapshot` before using
  the sync workflow for reliable Board/brain reconciliation.
- Refresh packaged ICAIRE automations so the morning dependency order is
  `icaire-share-updates`, `icaire-ingest-granola`, `sync-board-and-brain`,
  `icaire-prepare-standup`, then `icaire-check-update`.

## v0.1.1 - 2026-06-24

### Added

- Added `icaire-fanout-tasks` for copyable handoff prompts from remote ICAIRE
  task pages.

### Changed

- Changed `icaire-whats-next` to return a short `What's Next` bullet list by
  default, with fanout prompts handled by `icaire-fanout-tasks`.
- Updated the skill catalog and OpenAI agent prompts for the split task
  snapshot/fanout workflow.

### Agent update actions

- Refresh installed ICAIRE skill symlinks so `icaire-fanout-tasks` becomes
  available and `icaire-whats-next` uses the updated quick-list behavior.
- Run `python3 tests/check_skills.py` after updating and before reporting
  success.

## v0.1.0 - 2026-06-23

### Added

- Added the packaged `icaire-check-update` automation for safe release/update
  checks.

### Changed

- Renamed the report and deck skill display names to `ICAIRE: Make report` and
  `ICAIRE: Make deck`.

### Removed

- Removed the dedicated person-profile ingestion skill. Agents should use the
  relevant ingestion/update workflow and follow the live ICAIRE filing rules
  rather than treating one brain page type as a special workflow.

### Agent update actions

- Install or refresh the `icaire-check-update` automation from
  `automations/icaire-check-update/automation.toml`.
- Refresh installed ICAIRE skill symlinks so removed skills disappear and the
  report/deck display names update.
- Preserve teammate skill customizations as local commits before updating.
- Rebase local teammate commits after the upstream release and resolve conflicts
  by keeping both upstream improvements and teammate-specific enhancements when
  the intent is clear.
- Run `python3 tests/check_skills.py` after updating and before reporting
  success.
