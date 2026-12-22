---
owner: operator
date: 2026-12-21
status: active
---

# AGENTS.md — hummbl-commons

## Project

**hummbl-commons** — the canonical HUMMBL Commons repository: the shared,
authoritative store for the HUMMBL cohort curriculum canons.

## Scope

- In scope: cohort canons, curriculum templates, documentation, governance
  scaffolding, and repository maintenance.
- Out of scope: runtime code, secrets, session state, and unrelated fleet
  infrastructure.

## Setup

This is a documentation-only repository. Clone it and edit Markdown; there is
no install step and no runtime dependency.

```bash
git clone https://github.com/hummbl-io/hummbl-commons.git
cd hummbl-commons
```

## Testing

Run the repository's vendored documentation checks:

```bash
python scripts/docs-layout-check.py --root . --check
python scripts/docs_header_lint.py $(find . -name '*.md' -not -path './docs/README.md')
```

The `$(find …)` form requires bash or git-bash. On PowerShell, enumerate the
Markdown files and pass them explicitly.

CI is configured to run both checks on every push and pull request.

## Conventions

- Branches: `docs/<agent>/<short-desc>` (for example,
  `docs/opencode/commons-roadmap`).
- Commits: Conventional Commits (`docs:`, `feat:`, `fix:`, `chore:`).
- Canon changes require cross-check by an independent peer and operator
  ratification before merge.
- Superseded canon versions are retained for provenance; do not delete them.

## Boundaries

- The retired `hummbl-commons/hummbl-commons` twin in the separate
  `hummbl-commons` organization is not a source. Cite this repository only.
- Do not add runtime dependencies or executable code; this repository follows
  the repo-as-database posture. Scoped exception: the vendored doc-check
  scripts under `scripts/` are executable maintenance tooling kept in sync
  with `hummbl-io/agents`; do not fork their logic here.
- Do not commit secrets, credentials, or session state.
