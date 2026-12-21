# Branch triage: feat/agy/cloudflare-pages-publishing

**Owner:** operator
**Date:** 2026-12-21
**Status:** active

## Summary

The `feat/agy/cloudflare-pages-publishing` branch contains a complete
static-site build for HUMMBL Commons:

- `public/index.html` — a self-contained SPA
- `public/api/canons.json`, `measures.json`, `probes.json`, and `summary.json`
- `tools/build_site.py` — the site generator
- `tests/test_site_build.py` — build tests
- `.github/workflows/deploy-pages.yml` — a deployment workflow
- A broad governance-document set (`AGENTS.md`, `CONTRIBUTING.md`,
  `CONSTITUTION.md`, `KRINEIA.md`, `DOCTRINE.md`, and others)

## Disposition

- Do **not** merge this branch into the canonical docs-only repository now.
- The branch is a high-value salvage candidate for Milestone 4
  (integration and publication).
- Preferred path: revive it as a separate site repository, or adapt its
  generator and JSON endpoints when publication work begins.
- **Location:** the branch exists only as a local branch on Anvil
  (`feat/agy/cloudflare-pages-publishing`); it is not present on the
  GitHub remote and has no open pull request. Treat it as a local salvage
  candidate, not as a remote-available branch.
