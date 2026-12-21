#!/usr/bin/env python3
# Vendored from hummbl-io/agents scripts/docs_header_lint.py for CI portability.
# Keep in sync with the upstream agents repo; do not fork the logic here.
"""Lint markdown artifacts for the docs-header + corrections convention.

Codifies rules/_candidates/artifact-headers-and-corrections.md (proposed):
every claim-bearing durable artifact carries a header block near the top
with machine-findable Owner / Date / Status fields, and superseded or
refuted artifacts point at their replacement. Stdlib-only.

Header fields (frontmatter `key: value` or body `**Key:** value`):
  Owner          - producer identity (agent or operator)
  Date / as-of   - YYYY-MM-DD the artifact was last true
  Status         - must contain a complete vocabulary word: draft, candidate, proposed, active,
                   dormant, superseded, refuted, archived
  superseded-by  - REQUIRED when Status is superseded or refuted

Also recognized: inline [REFUTED YYYY-MM-DD: <pointer>] markers (date must
be well-formed). Code-fenced text is never matched.

Exit codes: 0 = all pass, 1 = failures, 2 = usage error.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import re
import subprocess
import sys
from pathlib import Path

# Windows consoles default to cp1252; artifact text may contain → and other
# non-cp1252 characters. Replace unencodable output chars instead of crashing
# mid-report (found 2026-11-15: run aborted at ~905 files on '\u2192').
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(errors="replace")

DATE = r"\d{4}-\d{2}-\d{2}"
DEFAULT_GRANDFATHER_CUTOFF = "2026-11-23"
STATUS_VOCAB = (
    "draft", "candidate", "proposed", "active",
    "dormant", "superseded", "refuted", "archived",
)
MAX_HEADER_LINES = 40
SKIP_DIRS = {".git", "node_modules", "_archived", "__pycache__"}

FIELD_RE = re.compile(
    r"^\s*(?:-\s*)?\*\*(Owner|Date|As-of|Status|Superseded-by)\**\**\s*[:：]\s*(.+?)\s*$"
    r"|^\s*(owner|date|as-of|status|superseded-by)\s*:\s*(.+?)\s*$",
    re.I,
)
# Fleet metadata convention: `| Owner | Operator |` table rows (rules docs).
TABLE_FIELD_RE = re.compile(
    r"^\|\s*\**(Owner|Date|As-?of|Status|Superseded-by)\**\**\s*\|\s*([^|]+?)\s*\|",
    re.I,
)
REFUTED_RE = re.compile(r"\[REFUTED\s+" + DATE + r":\s*\S[^\]\n]*\]")


def _strip_fences(text: str) -> list[str]:
    out = []
    fence_char, fence_length = None, 0
    for line in text.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker and fence_char is None:
            fence_char, fence_length = marker.group(1)[0], len(marker.group(1))
            continue
        if marker and marker.group(1)[0] == fence_char and len(marker.group(1)) >= fence_length:
            fence_char, fence_length = None, 0
            continue
        if fence_char is None:
            out.append(line)
    return out


def check_text(text: str) -> list[str]:
    """Return a list of violations (empty = pass) for one artifact."""
    body = _strip_fences(text)
    # Frontmatter shares the same fence filtering and significant-line budget.
    region = [
        ln for ln in body if ln.strip() and ln.strip() != "---"
    ][:MAX_HEADER_LINES]

    fields: dict[str, str] = {}
    for line in region:
        m = FIELD_RE.match(line)
        if m:
            if m.group(1):
                key, val = m.group(1).lower(), m.group(2)
            else:
                key, val = m.group(3).lower(), m.group(4)
            key = {"as-of": "date"}.get(key, key)
            fields.setdefault(key, val)
            continue
        t = TABLE_FIELD_RE.match(line)
        if t:
            key = t.group(1).lower().replace("as-of", "date")
            fields.setdefault(key, t.group(2))

    errors = []
    for required in ("owner", "date", "status"):
        if required not in fields:
            errors.append(f"missing header field: {required}")
    if "date" in fields and not re.search(DATE, fields["date"]):
        errors.append(f"Date/as-of is not YYYY-MM-DD: {fields['date']!r}")
    status = fields.get("status", "")
    status_words = set(re.findall(r"\b[a-z]+\b", status.lower()))
    if status and not status_words.intersection(STATUS_VOCAB):
        errors.append(
            f"Status vocabulary miss ({status!r}); expected one of: "
            + ", ".join(STATUS_VOCAB)
        )
    if status_words.intersection(("superseded", "refuted")):
        if not fields.get("superseded-by"):
            errors.append(
                "superseded/refuted artifact lacks a superseded-by pointer"
            )
    for m in re.finditer(r"\[REFUTED\s+([^\]\n]*)\]", "\n".join(body)):
        if not REFUTED_RE.fullmatch(m.group(0)):
            errors.append(
                f"malformed REFUTED marker (need [REFUTED YYYY-MM-DD: pointer]): "
                f"{m.group(0)[:60]!r}"
            )
    return errors


def check_path(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [f"unreadable: {exc}"]
    return check_text(text)


def _repo_last_modified_dates(repo_root: Path) -> dict[str, str]:
    """Map repo-relative POSIX paths to their latest git commit date (YYYY-MM-DD).

    Uses --no-renames in reverse-chronological log order and returns {} on git
    errors so any lookup failure fails closed.
    """
    try:
        proc = subprocess.run(
            [
                "git",
                "-c",
                "core.quotePath=false",
                "log",
                "--no-renames",
                "--format=COMMIT:%cs",
                "--name-only",
            ],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return {}
    if proc.returncode != 0:
        return {}
    dates: dict[str, str] = {}
    current_date: str | None = None
    for raw in proc.stdout.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("COMMIT:"):
            candidate = line[7:].strip()
            current_date = candidate if re.fullmatch(DATE, candidate) else None
            continue
        if current_date is not None:
            # First occurrence in reverse-chronological order is the latest commit.
            dates.setdefault(line.replace("\\", "/"), current_date)
    return dates


def _repo_tracked_paths(repo_root: Path) -> set[str] | None:
    """Return repo-relative POSIX paths currently tracked in the git index.

    Returns None on git errors so callers fail closed (never grandfather untracked files).
    """
    try:
        proc = subprocess.run(
            ["git", "-c", "core.quotePath=false", "ls-files", "-z"],
            cwd=str(repo_root),
            capture_output=True,
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    tracked: set[str] = set()
    for rec in proc.stdout.split(b"\x00"):
        if rec:
            tracked.add(rec.decode("utf-8", errors="replace").replace("\\", "/"))
    return tracked


def _repo_dirty_paths(repo_root: Path) -> set[str] | None:
    """Return repo-relative POSIX paths with staged, unstaged, or untracked edits.

    Returns None on git errors so callers fail closed (never grandfather dirty files).
    """
    try:
        proc = subprocess.run(
            ["git", "-c", "core.quotePath=false", "status", "--porcelain", "-z", "-uall"],
            cwd=str(repo_root),
            capture_output=True,
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    dirty: set[str] = set()
    tokens = proc.stdout.split(b"\x00")
    idx = 0
    while idx < len(tokens):
        rec = tokens[idx]
        idx += 1
        if not rec:
            continue
        if len(rec) < 4:
            return None
        status_xy = rec[:2].decode("ascii", errors="replace")
        path_str = rec[3:].decode("utf-8", errors="replace").replace("\\", "/")
        dirty.add(path_str)
        if "R" in status_xy or "C" in status_xy:
            if idx < len(tokens) and tokens[idx]:
                dirty.add(tokens[idx].decode("utf-8", errors="replace").replace("\\", "/"))
            idx += 1
    return dirty


def _git_last_modified_date(
    path: Path,
    cache: dict[Path, dict[str, str]] | None = None,
    tracked_cache: dict[Path, set[str] | None] | None = None,
    dirty_cache: dict[Path, set[str] | None] | None = None,
    parent_cache: dict[Path, Path | None] | None = None,
) -> str | None:
    """Return YYYY-MM-DD when clean tracked ``path`` was last committed, or None.

    Fails closed (returns None) if ``path`` is not currently tracked, has
    working-tree/index edits, or history cannot be read, so changed/new docs
    are always linted.
    """
    try:
        resolved = path.resolve()
        if not resolved.exists():
            return None
        parent = resolved.parent
        if parent_cache is not None and parent in parent_cache:
            repo_root = parent_cache[parent]
        else:
            top = subprocess.run(
                ["git", "rev-parse", "--show-toplevel"],
                cwd=str(parent),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=15,
            )
            if top.returncode != 0 or not top.stdout.strip():
                repo_root = None
            else:
                repo_root = Path(top.stdout.strip()).resolve()
            if parent_cache is not None:
                parent_cache[parent] = repo_root
    except (OSError, subprocess.SubprocessError):
        return None
    if repo_root is None:
        return None
    try:
        rel = resolved.relative_to(repo_root).as_posix()
    except (OSError, ValueError):
        return None
    if tracked_cache is not None:
        if repo_root not in tracked_cache:
            tracked_cache[repo_root] = _repo_tracked_paths(repo_root)
        tracked_paths = tracked_cache[repo_root]
    else:
        tracked_paths = _repo_tracked_paths(repo_root)
    if tracked_paths is None or rel not in tracked_paths:
        return None
    if dirty_cache is not None:
        if repo_root not in dirty_cache:
            dirty_cache[repo_root] = _repo_dirty_paths(repo_root)
        dirty_paths = dirty_cache[repo_root]
    else:
        dirty_paths = _repo_dirty_paths(repo_root)
    if dirty_paths is None or rel in dirty_paths:
        return None
    if cache is not None:
        if repo_root not in cache:
            cache[repo_root] = _repo_last_modified_dates(repo_root)
        repo_dates = cache[repo_root]
    else:
        repo_dates = _repo_last_modified_dates(repo_root)
    return repo_dates.get(rel)


def iter_markdown(paths: list[str]):
    for p in paths:
        path = Path(p)
        if not path.exists():
            # Let check_path report an unreadable explicit input instead of
            # silently claiming success without checking it.
            yield path
        elif path.is_file() and path.suffix == ".md":
            yield path
        elif path.is_dir():
            for sub in sorted(path.rglob("*.md")):
                if not (set(sub.parts) & SKIP_DIRS):
                    yield sub


def self_check() -> int:
    good = "---\nstatus: active\n---\n# T\n**Owner:** opencode\n**Date:** 2026-10-03\n**Status:** active\n"
    bad = "# T\nsome claim\n"
    superseded = (
        "**Owner:** opencode\n**Date:** 2026-10-01\n**Status:** superseded\n"
        "superseded-by: docs/research/new.md\n"
    )
    refuted_marker = (
        "**Owner:** opencode\n**Date:** 2026-10-01\n**Status:** active\n"
        "The old claim. [REFUTED 2026-10-03: bus de68f884]\n"
    )
    bad_marker = (
        "**Owner:** opencode\n**Date:** 2026-10-01\n**Status:** active\n"
        "[REFUTED recently: somewhere]\n"
    )
    ok = True
    for name, sample, expect_pass in (
        ("good", good, True), ("bad", bad, False),
        ("superseded-ok", superseded, True),
        ("refuted-marker-ok", refuted_marker, True),
        ("refuted-marker-bad", bad_marker, False),
    ):
        errs = check_text(sample)
        passed = (not errs) if expect_pass else bool(errs)
        print(f"  {'PASS' if passed else 'FAIL'}  self-check/{name}")
        ok &= passed
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="docs_header_lint",
        description="Enforce the artifact docs-header + corrections convention",
    )
    ap.add_argument("paths", nargs="*", help="markdown files or directories")
    ap.add_argument("--strict", action="store_true", default=True)
    ap.add_argument(
        "--since",
        default=None,
        help="only exempt clean tracked files whose latest git commit is before YYYY-MM-DD; new, modified, and untracked files are always linted",
    )
    ap.add_argument("--self-check", action="store_true")
    args = ap.parse_args(argv)

    if args.self_check:
        return self_check()
    if args.since is not None:
        if not re.fullmatch(DATE, args.since):
            print(f"ERROR: --since must be YYYY-MM-DD, got {args.since!r}", file=sys.stderr)
            return 2
        try:
            datetime.strptime(args.since, "%Y-%m-%d")
        except ValueError:
            print(f"ERROR: --since is not a valid calendar date: {args.since!r}", file=sys.stderr)
            return 2
    if not args.paths:
        ap.print_usage()
        return 2

    failures = 0
    grandfathered = 0
    date_cache: dict[Path, dict[str, str]] = {}
    tracked_cache: dict[Path, set[str] | None] = {}
    dirty_cache: dict[Path, set[str] | None] = {}
    parent_cache: dict[Path, Path | None] = {}
    for path in iter_markdown(args.paths):
        if args.since is not None:
            last_mod = _git_last_modified_date(
                path,
                cache=date_cache,
                tracked_cache=tracked_cache,
                dirty_cache=dirty_cache,
                parent_cache=parent_cache,
            )
            if last_mod is not None and last_mod < args.since:
                grandfathered += 1
                print(f"SKIP  {path} (grandfathered {last_mod} < {args.since})")
                continue
        errs = check_path(path)
        if errs:
            failures += 1
            print(f"FAIL  {path}")
            for e in errs:
                print(f"      - {e}")
        else:
            print(f"PASS  {path}")
    suffix = f", {grandfathered} grandfathered" if grandfathered else ""
    print(f"\n{failures} failing file(s){suffix}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
