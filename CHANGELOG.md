# Changelog

This repo is moving toward release-based updates for ICAIRE agents.

Each release entry should include an `Agent update actions` section. Update
agents must read and apply those actions after pulling the release.

## Unreleased

### Added

- Added the packaged `icaire-check-update` automation for safe release/update
  checks.

### Agent update actions

- Install or refresh the `icaire-check-update` automation from
  `automations/icaire-check-update/automation.toml`.
- Preserve teammate skill customizations as local commits before updating.
- Rebase local teammate commits after the upstream release and resolve conflicts
  by keeping both upstream improvements and teammate-specific enhancements when
  the intent is clear.
- Run `python3 tests/check_skills.py` after updating and before reporting
  success.
