#!/usr/bin/env python3
# Vendored from hummbl-io/agents scripts/docs-layout-check.py for CI portability.
# Keep in sync with the upstream agents repo; do not fork the logic here.
"""Check (and optionally apply) the fleet docs layout standard for one repository.

Standard (rules/docs-layout-standard.md):
  * Root keeps only the standard files (README, AGENTS/CLAUDE/GEMINI, CONTRIBUTING, CHANGELOG,
    LICENSE*, SECURITY, CODE_OF_CONDUCT, CODEOWNERS, DOCTRINE, CONSTITUTION) plus whatever the
    repo lists in .docs-layout.json "root_allow".
  * Every other Markdown file lives under docs/<subdir>/ where subdir is one of DOCS_SUBDIRS.
  * docs/ itself holds no loose files except README.md (the index).
  * AAR*, aar-*, PROPOSAL*, HANDOFF*, SITREP* files anywhere outside docs/ (and outside the
    repo's "exempt_dirs") belong in docs/aar, docs/proposals, docs/handoffs, docs/operations.

Modes:
  --check  (default) print violations, exit 1 if any.
  --plan   print the moves the heuristics would make (old -> new), exit 0.
  --apply  perform the moves with `git mv`, rewrite Markdown links and exact path strings in
           text/code files, and write docs/README.md. Requires a clean index.
  --json   machine-readable output for --check.

Stdlib only (fleet dep-check convention).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

VERSION = "docs-layout-check/0.1.0"
STANDARD_ROOT = {
    "README.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "LICENSE.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "CODEOWNERS.md", "DOCTRINE.md", "CONSTITUTION.md",
}
DOCS_SUBDIRS = [
    "adr", "aar", "proposals", "research", "review", "audits", "operations", "handoffs",
    "architecture", "policy", "bizdev", "case-studies", "evaluations", "newsletter", "rule-audits",
    "agent-surface-consolidation", "audit", "mesh-crawl-ledgers", "schemas", "evidence", "doctrine",
]
SUBDIR_PURPOSE = {
    "adr": "architecture decision records", "aar": "after-action reports and lessons",
    "proposals": "proposals awaiting or after decision", "research": "research notes and digests",
    "review": "peer reviews and review packets", "audits": "audits, inventories and scans",
    "operations": "runbooks, playbooks, plans, status and operator notes", "handoffs": "session handoffs and branch closures",
    "architecture": "specs, templates, option spaces, reference maps", "policy": "policies",
    "bizdev": "business development", "case-studies": "case studies", "evaluations": "evaluations",
    "newsletter": "newsletter issues", "rule-audits": "rule audits",
}
STRAY_RE = re.compile(r"^(AAR[-_]|aar[-_]|PROPOSAL[-_]|HANDOFF[-_]|SITREP[-_])", re.I)
SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", ".pytest_cache", ".mypy_cache"}
TEXT_EXT = {".md", ".py", ".ps1", ".sh", ".json", ".yml", ".yaml", ".toml", ".txt", ".cmd", ".bat", ".rst"}


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=False).stdout


def load_overrides(root: Path) -> dict:
    p = root / ".docs-layout.json"
    if p.is_file():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"WARN: .docs-layout.json unreadable: {e}", file=sys.stderr)
    return {}


def tracked_files(root: Path) -> list[str]:
    out = git(root, "ls-files")
    return [l.strip() for l in out.splitlines() if l.strip()]


def classify(name: str) -> str:
    """Heuristic docs subdir for a loose file name."""
    b = name.lower()
    if STRAY_RE.match(name):
        head = b.split("-")[0].split("_")[0]
        return {"aar": "aar", "proposal": "proposals", "handoff": "handoffs", "sitrep": "operations"}[head]
    if "aar" in re.split(r"[-_.]", b):
        return "aar"
    if "proposal" in b:
        return "proposals"
    if any(k in b for k in ("closure", "handoff")):
        return "handoffs"
    if any(k in b for k in ("investigation", "research", "findings")):
        return "research"
    if "review" in b:
        return "review"
    if any(k in b for k in ("doctrine", "constitution", "invariants", "primitives")):
        return "doctrine"
    if any(k in b for k in ("license", "licence", "trademark", "commercial", "legal", "privacy", "terms")):
        return "policy"
    if any(k in b for k in ("audit", "inventory", "scan", "receipt")):
        return "audits"
    if any(k in b for k in ("megaplan", "directive", "status", "playbook", "cleanup", "todo", "closure",
                            "provisioning", "standard", "lessons", "summary")):
        return "operations"
    if any(k in b for k in ("spec", "architecture", "option-space", "consolidation", "template", "reference",
                            "map", "model", "execution")):
        return "architecture"
    if name.endswith((".json", ".txt", ".csv")):
        return "audits"
    return "research"


# Evidence directories whose files are content-addressed (ledger sha256 pins, receipt chains).
# They are exempt from moves by default and are never rewritten, even for a moved path:
# a byte change breaks the pin (2026-09-17 wave 2 batch B, hummbl-cyber-workbench receipts/).
PINNED_DIRS = {"receipts", "_receipts", "ledger", "ledgers", "_ledger"}


def _pinned(parts: list[str], exempt: set[str]) -> bool:
    return any(part in PINNED_DIRS or part in exempt for part in parts)


def violations(root: Path, ov: dict) -> tuple[list[dict], list[tuple[str, str]]]:
    root_allow = STANDARD_ROOT | set(ov.get("root_allow", []))
    exempt = set(ov.get("exempt_dirs", [])) | PINNED_DIRS
    viol: list[dict] = []
    moves: list[tuple[str, str]] = []
    files = tracked_files(root)
    if "README.md" not in files:
        viol.append({"kind": "missing_readme", "path": "README.md"})
    if "docs/README.md" not in files:
        viol.append({"kind": "missing_docs_index", "path": "docs/README.md"})
    for f in files:
        parts = f.split("/")
        if any(p in SKIP_DIRS for p in parts):
            continue
        if len(parts) >= 2 and _pinned(parts[:-1], exempt):
            continue
        if len(parts) == 1 and f.endswith(".md") and f not in root_allow:
            target = f"docs/{classify(f)}/{f}"
            viol.append({"kind": "root_markdown", "path": f, "suggest": target})
            moves.append((f, target))
        elif len(parts) == 2 and parts[0] == "docs" and parts[1] != "README.md":
            target = f"docs/{classify(parts[1])}/{parts[1]}"
            viol.append({"kind": "docs_loose_file", "path": f, "suggest": target})
            moves.append((f, target))
        elif len(parts) == 2 and parts[0] == "docs" and parts[1] not in DOCS_SUBDIRS and not parts[1].endswith(".md"):
            pass
        elif parts[0] != "docs" and parts[0] not in exempt and len(parts) >= 2 and STRAY_RE.match(parts[-1]):
            target = f"docs/{classify(parts[-1])}/{parts[-1]}"
            viol.append({"kind": "stray_report", "path": f, "suggest": target})
            moves.append((f, target))
    return viol, moves


LINK_RE = re.compile(r"(\]\()([^)\s#]+)(#[^)]*)?(\))")
TICK_RE = re.compile(r"(`)([^`\n]+?\.(?:md|json|txt|csv))(`)")
EXTENSIONLESS_TEXT = {"CODEOWNERS", "Makefile", "Dockerfile", "LICENSE"}


def _is_text(p: Path) -> bool:
    return p.suffix.lower() in TEXT_EXT or p.name in EXTENSIONLESS_TEXT or (p.suffix == "" and p.name.isupper())


def rewrite_references(root: Path, moves: list[tuple[str, str]], exempt: set[str] | None = None) -> int:
    """Rewrite links/mentions of moved files. Returns number of files changed.

    Fixes from the 2026-09-17 wave 3 batch 1 children reports: no double-prefixing (a moved
    root file's bare name is never rewritten inside a longer path), ambiguous basenames are not
    mapped, relative links INSIDE a moved file are re-based from its old location to its new
    one, and extensionless text files such as CODEOWNERS are covered.
    """
    exempt = set(exempt or ())
    old_to_new = {o: n for o, n in moves}
    new_to_old = {n: o for o, n in moves}
    name_counts: dict[str, int] = {}
    for o in old_to_new:
        name_counts[Path(o).name] = name_counts.get(Path(o).name, 0) + 1
    old_names = {Path(o).name: n for o, n in moves if name_counts[Path(o).name] == 1}
    # longest old path first so "docs/ROADMAP.md" is handled before "ROADMAP.md"
    olds_by_len = sorted(old_to_new, key=len, reverse=True)
    changed = 0
    for f in tracked_files(root):  # tracked_files reflects post-move paths
        p = root / f
        if not p.is_file() or not _is_text(p):
            continue
        if any(part in SKIP_DIRS for part in f.split("/")):
            continue
        if _pinned(f.split("/")[:-1], exempt):
            continue  # content-addressed evidence: a rewritten path would break its hash pin
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        orig = text
        here_new = Path(f).parent
        here_old = Path(new_to_old[f]).parent if f in new_to_old else here_new
        is_md = p.suffix.lower() == ".md"

        def resolve(target: str) -> str | None:
            """Return the new root-relative path a link should point at, or None to leave it."""
            t = target.strip()
            if not t or t.startswith(("http://", "https://", "mailto:", "#")):
                return None
            if t.startswith("/"):
                cand = t.lstrip("/")
            else:
                cand = os.path.normpath(str(here_old / t)).replace("\\", "/")
            if cand in old_to_new:
                return old_to_new[cand]
            if t in old_to_new:
                return old_to_new[t]
            if "/" not in t and t in old_names:
                return old_names[t]
            if f in new_to_old and (root / cand).exists():
                return cand  # unchanged target, but this file moved: re-base the relative link
            return None

        def relink(m: re.Match) -> str:
            new = resolve(m.group(2))
            if not new:
                return m.group(0)
            rel = os.path.relpath(new, str(here_new)).replace("\\", "/") if is_md else new
            return f"{m.group(1)}{rel}{m.group(3) or ''}{m.group(4)}"

        if is_md:
            def retick(m: re.Match) -> str:
                inner = m.group(2)
                new = old_to_new.get(inner) or (old_names.get(inner) if "/" not in inner else None)
                return f"`{new}`" if new else m.group(0)
            # never rewrite inside fenced code blocks: they are examples, not references
            # (wave 3 batch 1: a docsify example `docs/_sidebar.md` in a skill was rewritten)
            segments = re.split(r"(^```.*?^```[ \t]*$)", text, flags=re.M | re.S)
            for i, seg in enumerate(segments):
                if seg.startswith("```"):
                    continue
                seg = LINK_RE.sub(relink, seg)
                seg = TICK_RE.sub(retick, seg)
                segments[i] = seg
            text = "".join(segments)
        else:
            for o in olds_by_len:
                n = old_to_new[o]
                # exact root-relative path, not already inside the new path, not preceded by a path char
                text = re.sub(r"(?<![\w/.-])" + re.escape(o) + r"(?![\w-])", n, text)
        if text != orig:
            p.write_text(text, encoding="utf-8", newline="\n")
            changed += 1
    return changed


def write_index(root: Path) -> None:
    docs = root / "docs"
    docs.mkdir(exist_ok=True)  # a repo with no docs/ yet still gets an index (wave 3 batch 5, hummbl-commons)
    lines = ["# Documentation index", "",
             "Layout follows `rules/docs-layout-standard.md`: one subdirectory per document class;",
             "no loose files at this level. Generated by `scripts/docs-layout-check.py --apply`;",
             "regenerate rather than hand-edit. Run it from the repository root:", "",
             "```bash",
             "python scripts/docs-layout-check.py --root . --apply",
             "```", "",
             "| Directory | Purpose | Files |", "| --- | --- | ---: |"]
    for d in sorted(p for p in docs.iterdir() if p.is_dir()):
        n = sum(1 for _ in d.rglob("*") if _.is_file())
        lines.append(f"| `{d.name}/` | {SUBDIR_PURPOSE.get(d.name, '')} | {n} |")
    (docs / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help="explicit check mode (the default when no other mode is given)")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    ov = load_overrides(root)
    viol, moves = violations(root, ov)
    if a.apply:
        if git(root, "diff", "--cached", "--name-only").strip():
            print("index not clean; commit or unstage first", file=sys.stderr)
            return 2
        for o, n in moves:
            (root / n).parent.mkdir(parents=True, exist_ok=True)
            r = subprocess.run(["git", "-C", str(root), "mv", o, n], capture_output=True, text=True)
            print(("moved " if r.returncode == 0 else "FAILED ") + f"{o} -> {n}" + ("" if r.returncode == 0 else f": {r.stderr.strip()}"))
        n_changed = rewrite_references(root, moves, set(ov.get("exempt_dirs", [])))
        write_index(root)
        print(f"moves: {len(moves)}; files with rewritten references: {n_changed}; docs/README.md written")
        viol, _ = violations(root, ov)
    if a.plan and not a.apply:
        for o, n in moves:
            print(f"{o} -> {n}")
        print(f"{len(moves)} moves planned")
        return 0
    if a.json:
        print(json.dumps({"version": VERSION, "root": str(root), "violations": viol}, indent=1))
    else:
        for v in viol:
            print(f"{v['kind']:18s} {v['path']}" + (f"  -> {v['suggest']}" if v.get('suggest') else ""))
        print(f"{VERSION}: {len(viol)} violation(s)")
    return 1 if viol else 0


if __name__ == "__main__":
    sys.exit(main())
