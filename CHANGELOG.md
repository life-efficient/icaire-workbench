# Changelog

This repo is moving toward release-based updates for ICAIRE agents.

Each release entry should include an `Agent update actions` section. Update
agents must read and apply those actions after pulling the release.

## Unreleased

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
