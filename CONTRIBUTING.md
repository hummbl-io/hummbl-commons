---
owner: operator
date: 2026-12-21
status: active
---

# Contributing to HUMMBL Commons

Thanks for helping improve the HUMMBL cohort curriculum canons.

## How to propose a change

1. Fork or branch from `main` using the `docs/<agent>/<short-desc>` naming
   convention.
2. Make your change in Markdown.
3. Run the repository's vendored documentation checks:

   ```bash
   python scripts/docs-layout-check.py --root . --check
   python scripts/docs_header_lint.py $(find . -name '*.md' -not -path './docs/README.md')
   ```

   The `$(find …)` form requires bash or git-bash. On PowerShell, enumerate
   the Markdown files and pass them explicitly.

4. Open a pull request with a clear description and link any related issues.

## Canon changes

Canon content is versioned. A substantive change creates a new dated file and
retains the superseded version; a current-pointer file references the active
canon. Every canon change requires:

- cross-check by an independent peer, and
- operator ratification before merge.

## Documentation headers

Every claim-bearing Markdown artifact carries an `Owner`, `Date`, and
`Status` header. Use the vocabulary from `docs_header_lint.py`:
`draft`, `candidate`, `proposed`, `active`, `dormant`, `superseded`,
`refuted`, or `archived`.

## License

By contributing, you agree your contributions are licensed under
MIT OR Apache-2.0, at the user's option.
