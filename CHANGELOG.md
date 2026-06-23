# Changelog

This repo is moving toward release-based updates for ICAIRE agents.

Each release entry should include an `Agent update actions` section. Update
agents must read and apply those actions after pulling the release.

## Unreleased

### Added

- Added `sync-board-and-brain` as a general-purpose ICAIRE skill and automation
  for review-first reconciliation between ICAIRE Board, the remote ICAIRE brain,
  and recent ICAIRE-relevant Codex threads.

### Agent update actions

- Install or refresh the `sync-board-and-brain` skill and automation.
- Confirm the ICAIRE Board MCP deployment exposes `board_snapshot` before using
  the sync workflow for reliable Board/brain reconciliation.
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
