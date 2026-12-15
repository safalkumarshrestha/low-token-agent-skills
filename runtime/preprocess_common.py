"""Shared low-token preprocessing helper for Tier-3 skill scripts."""

from __future__ import annotations

import json
import pathlib
import re
import sys

SKIP_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".pytest_cache",
    ".skill_cache",
    ".tmp_outputs",
}


def _scan_file(
    file_path: pathlib.Path,
    pattern: re.Pattern[str] | None,
    root: pathlib.Path | None = None,
    max_hits: int = 15,
) -> tuple[int, list[dict]]:
    """Return (line_count, signal_hits) for a UTF-8 text file."""
    try:
        text = file_path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return 0, []

    lines = text.splitlines()
    hits: list[dict] = []
    if pattern is not None:
        rel = str(file_path.relative_to(root)) if root else str(file_path)
        for idx, line in enumerate(lines, start=1):
            m = pattern.search(line)
            if m:
                hits.append(
                    {
                        "file": rel.replace("\\", "/"),
                        "line": idx,
                        "signal": m.group(0)[:40],
                        "snippet": line.strip()[:120],
                    }
                )
                if len(hits) >= max_hits:
                    break
    return len(lines), hits


def run_preprocess(
    skill: str,
    summary: str,
    extensions: list[str],
    signals: list[str],
    checks: list[str],
    argv: list[str] | None = None,
) -> dict:
    """Inspect a target path or task query and emit compact JSON."""
    args = sys.argv[1:] if argv is None else argv
    target_str = args[0] if args else "."
    target = pathlib.Path(target_str)
    pattern = re.compile("|".join(signals), re.IGNORECASE) if signals else None

    result: dict = {
        "status": "ok",
        "skill": skill,
        "summary": summary,
        "args": args,
        "checks": checks,
    }

    if target.is_file():
        line_count, hits = _scan_file(target, pattern)
        result.update(
            {
                "mode": "file",
                "target": str(target),
                "bytes": target.stat().st_size,
                "lines": line_count,
                "signal_hits": hits,
            }
        )
        return result

    if target.is_dir():
        ext_set = {e.lower() for e in extensions}
        matched_files: list[dict] = []
        all_hits: list[dict] = []
        scanned = 0

        for path in sorted(target.rglob("*")):
            if any(part in SKIP_DIRS for part in path.parts):
                continue
            if not path.is_file():
                continue
            scanned += 1
            if scanned > 500:
                break
            if ext_set and path.suffix.lower() not in ext_set and path.name.lower() not in ext_set:
                continue
            remaining = max(0, 15 - len(all_hits))
            line_count, hits = _scan_file(path, pattern, root=target, max_hits=remaining)
            all_hits.extend(hits)
            if len(matched_files) < 15:
                matched_files.append(
                    {
                        "file": str(path.relative_to(target)).replace("\\", "/"),
                        "lines": line_count,
                    }
                )

        result.update(
            {
                "mode": "directory",
                "target": str(target),
                "files_scanned": scanned,
                "relevant_files": matched_files,
                "signal_hits": all_hits,
            }
        )
        return result

    result.update(
        {
            "mode": "query",
            "query": " ".join(args),
            "watched_extensions": extensions,
            "watched_signals": signals,
        }
    )
    return result


def emit_preprocess(
    skill: str,
    summary: str,
    extensions: list[str],
    signals: list[str],
    checks: list[str],
) -> None:
    """Run preprocessing and print compact JSON to stdout."""
    print(json.dumps(run_preprocess(skill, summary, extensions, signals, checks), indent=2))
