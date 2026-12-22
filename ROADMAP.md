# HUMMBL Commons Roadmap

**Status:** Draft
**Date:** 2026-12-21
**Milestone:** M0 — planning
**Owner:** Operator + coronal-lead
**Source of truth:** this document
**Peer review:** devin (coronal-lead), 2026-12-21 — adopt with edits

HUMMBL Commons is the canonical shared store for the HUMMBL cohort
curriculum canons. This roadmap sequences the repository from its current
two-canon draft state to a stable, assessed, and integrated curriculum
commons.

> **Milestone vs. curriculum phase.** Milestones below are repository
> maturity stages, not the `Phase` field used inside the canons. Where a
> curriculum phase is meant, it is named explicitly: CLP and Eval are
> curriculum Phase 2; Security is curriculum Phase 3.

---

## Current state (M0)

- Two current DRAFT v0.2 canons: **Bus Protocol** and **Governance**.
  The Bus canon cites live `hummbl-io/agents` rules; the Governance canon
  retains its founder-mode corpus as a labeled historical case study with a
  live-source map. The v0.1 files are retained as superseded provenance.
- `README.md`, `SECURITY.md`, `ROADMAP.md`, and `CHANGELOG.md` are present.
- Licensing is **resolved**: the root `LICENSE` points to the dual
  MIT OR Apache-2.0 license files (PR #4, 2026-12-17).
- Governance scaffolding is present: `AGENTS.md`, `CONTRIBUTING.md`,
  `CODEOWNERS`, and a docs CI workflow.
- The docs layout check reports zero violations, and `docs/README.md`
  is generated.
- One open docs-audit issue (#2, 2026-12-15) remains; its license finding
  is already resolved by PR #4, and the remaining findings are addressed
  in the current remediation branch.
- A branch triage note records the `feat/agy/cloudflare-pages-publishing`
  static-site branch as a Milestone 4 salvage candidate.

---

## Milestone 1 — Audit remediation and canon stabilization (v0.2)

**Focus:** Close the open docs audit and bring the two existing canons to a
stable, current state.

- Resolve every remaining finding in issue #2: stale organization
  references, machine-specific paths, Gitea/founder-mode references, and
  formatting. The license finding is already resolved by PR #4 and needs
  no further action beyond keeping `README.md` and `SECURITY.md` aligned
  with the dual MIT OR Apache-2.0 ruling.
- Add `AGENTS.md` and `CONTRIBUTING.md`; keep `CODEOWNERS` and the
  `.github/` docs workflow in sync as CI grows.
- Add the companion documents the canons reference but the repo lacks:
  cohort doctrine and provenance ledger.
- Formalize the document-level status ladder (Draft → Candidate → Current →
  Superseded → Historical case study) and the change-control procedure;
  claim-level `[Status: ...]` tagging inside canons is already defined and
  extended with the Historical case study status.
- Pin the canon version-bump mechanism: a bump creates a new dated file and
  retains the superseded file; a current-pointer file (for example
  `bus-protocol.md`) references the active version. Start `CHANGELOG.md`
  with the v0.2 bump.
- Add `ROADMAP.md` to `.docs-layout.json` `root_allow` with a dated note;
  this file is a top-level strategic planning document, not a classed
  report.
- Regenerate `docs/README.md` after documentation changes by running
  `scripts/docs-layout-check.py --apply` from the repository root; the
  stdlib checker scripts are vendored from `hummbl-io/agents` for CI
  portability and kept in sync with upstream.

**Acceptance criteria**

- Issue #2 is closed with each finding fixed or explicitly dispositioned;
  the license finding is recorded as already resolved by PR #4.
- Each remediation PR links back to issue #2 and the relevant parent
  trackers in `hummbl-io/agents` (#2707, #2711, #2712).
- Both canons are bumped to v0.2 and cite only current canonical sources.
- `docs-layout-check.py --check` reports zero violations.
- `CHANGELOG.md` exists and records the v0.2 change.
- No broken internal or external links remain.

---

## Milestone 2 — Curriculum expansion (v0.3)

**Focus:** Make canon authoring repeatable and add the curriculum Phase 2
knowledge areas.

- Define the standard canon template first: purpose, status semantics,
  prerequisites, learning objectives, canonical sources, curriculum
  structure, assessment criteria, evidence invariants, cross-references,
  open questions, and approval/change control.
- Add the **CLP** canon (curriculum Phase 2).
- Add the **Eval** canon (curriculum Phase 2).
- Cross-link each canon to the relevant `hummbl-io/agents` rules and
  `hummbl-io/apex-nexus` surfaces.

**Acceptance criteria**

- The canon template is merged under `docs/`.
- Minimum: one of CLP or Eval is merged and cross-checked. Target: both.
- All cross-references resolve.

---

## Milestone 3 — Security canon and peak expression measures (v0.4)

**Focus:** Add the curriculum Phase 3 knowledge area and turn the canons
into a measurable mastery standard.

- Add the **Security** canon (curriculum Phase 3).
- Populate the assessment criteria and exam question format for each canon.
- Define peak expression measures and readiness probes per knowledge area.
- Add automated documentation validation to CI: link check, status-tag
  lint, and docs-layout check.
- Establish a quarterly currency-review cadence that includes the canons,
  `ROADMAP.md`, and the audit docs; the coronal-lead owns the review and
  the operator ratifies changes.

**Acceptance criteria**

- The Security canon is merged and cross-checked.
- Every canon has a populated assessment section and peak expression
  measures.
- CI runs the documentation checks on every push and pull request.
- The review cadence is documented and owned.

---

## Milestone 4 — Integration and publication (v0.5)

**Focus:** Make HUMMBL Commons the entry point for cohort onboarding.

- Coordination-gated: integrate the commons with `hummbl-io/apex-nexus`
  and the cohort onboarding flow; each integration requires a PR in the
  target repository.
- Generate reading paths from the canons. Automated study-guide generation
  is post-v0.5 tooling and out of scope for this roadmap.
- Publish versioned releases with SemVer and maintain the `CHANGELOG.md`.
- Add `CODEOWNERS` and `.github/` CI configuration consistent with fleet
  standards.

**Acceptance criteria**

- The cohort onboarding path references this repository as the canonical
  source.
- A v0.5 release is tagged with release notes.
- `CODEOWNERS` and `.github/` are present and enforced.
- Reading paths are published and linked from the `README.md`.

---

## Milestone 5 — Production maturity (v1.0)

**Focus:** Complete, stable, self-maintaining curriculum commons.

- Complete the remaining planned knowledge areas through curriculum
  Phase 3.
- Formalize canon versioning and superseded-version retention.
- Maintain a complete provenance ledger and superseded-version archive.
- Add regression checks that detect canon drift from the live fleet rules.

**Acceptance criteria**

- A v1.0 release is published.
- All planned canons are present, current, and cross-checked.
- The provenance ledger is complete and automated checks are green.

---

## Governance and change control

Every canon change follows the repository's change-control procedure:
cross-check by an independent peer, operator ratification, and versioned
promotion. Superseded versions are retained for provenance. The retired
`hummbl-commons/hummbl-commons` twin in the separate organization is not a
source; cite this repository only.

---

## Progress log

- **2026-12-21** — Milestone 1 remediation branch opened: both canons bumped
  to v0.2 with current canonical source references; v0.1 files marked
  superseded with pointers; `AGENTS.md`, `CONTRIBUTING.md`, `CODEOWNERS`,
  and a docs CI workflow added; `CHANGELOG.md` started at 0.2.0;
  `docs/README.md` generated; the 2026-08-23 audit moved to `docs/audits/`;
  and the static-site branch triage recorded.
- **2026-12-21** — Independent peer review (devin) rejected the first head.
  Remediation: Bus source table consolidated to four live
  `hummbl-io/agents` rules; Module 6 marked a historical case study;
  Governance canon gained a live-source map and an explicit
  historical-case-study scope note; the trust table was updated to the
  current all-TRUSTED roster; the DECISION doctrine was corrected to
  operator-only with the consensus path marked designed-inert; the host
  list was updated; the branch-triage note now records the branch's
  local-only location; and the header-lint instructions now exclude the
  generated `docs/README.md` index.
- **2026-12-21** — Vendored `docs-layout-check.py` and
  `docs_header_lint.py` from `hummbl-io/agents` so the docs workflow is
  self-contained and does not clone a foreign repository; added
  least-privilege workflow permissions and a `.gitignore` for Python
  bytecode.
- **2026-12-21** — Finished the historical-case-study sweep: added the
  status to both canons' vocabularies, retagged Bus Module 6 and Governance
  Modules 2, 4, 5, and 6 with live-equivalent pointers, removed the
  internal bus file path from the public Bus canon, and marked the missing
  companion cohort documents as planned.
