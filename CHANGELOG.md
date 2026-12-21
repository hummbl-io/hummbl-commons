---
owner: operator
date: 2026-12-21
status: active
---

# Changelog

All notable changes to this repository are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and versioning follows [SemVer](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2026-12-21

### Added

- `ROADMAP.md` with five milestones from audit remediation to v1.0.
- `.docs-layout.json` placing `ROADMAP.md` in `root_allow`.
- `AGENTS.md`, `CONTRIBUTING.md`, and `CODEOWNERS`.
- `.github/workflows/docs.yml` running the vendored docs layout and header checks.
- `docs/README.md` documentation index.
- Current-pointer files for the Bus Protocol and Governance canons.
- Branch triage note for `feat/agy/cloudflare-pages-publishing`.

### Changed

- Bumped both cohort canons to v0.2: the Bus canon now cites live
  `hummbl-io/agents` rules, and the Governance canon adds a live-source map
  while retaining its founder-mode corpus as a labeled historical case study.
- Labeled retired `founder-mode` and `.claude/rules` references as historical
  and mapped them to current `hummbl-io/agents` sources.
- Swept the Bus and Governance module bodies so historical-case-study modules
  no longer carry inline `[Status: Current]` tags.
- Reconciled the exam-facing mastery standard and reproduction requirement with
  the historical-case-study status.
- Added a scoped exception to the repo-as-database boundary for the vendored
  doc-check scripts.
- Removed the internal bus file path from the public Bus canon.
- Moved `docs/AUDIT-2026-08-23.md` to `docs/audits/`.

### Fixed

- Added missing documentation headers to `README.md`, `SECURITY.md`,
  `ROADMAP.md`, and the audit note.
- Added a final newline to `SECURITY.md`.

## [0.1.0] - 2026-08-15

### Added

- Initial Bus Protocol and Governance cohort canons (v0.1, DRAFT).
