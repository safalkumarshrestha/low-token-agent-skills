"""Compact git diff & history preprocessor for commit messages, PRs, and changelogs."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
from collections import Counter


def _git(args: list[str], cwd: pathlib.Path) -> str:
    proc = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True)
    return proc.stdout.strip() if proc.returncode == 0 else ""


def _infer_type(files: list[str], diff_text: str) -> str:
    if not files:
        return "chore"
    if all(f.endswith((".md", ".mdx", ".rst")) or f.startswith("docs/") for f in files):
        return "docs"
    if all("test" in f.lower() for f in files):
        return "test"
    if any(f.startswith(".github/") or f.endswith(("Dockerfile", ".yml", ".yaml")) for f in files) and all(
        ".py" not in f and ".ts" not in f for f in files
    ):
        return "ci"
    if re.search(r"\b(fix|bug|patch|hotfix|error|crash)\b", diff_text, re.IGNORECASE):
        return "fix"
    if re.search(r"^\+\s*(def |class |export |function )", diff_text, re.MULTILINE):
        return "feat"
    return "refactor"


def analyze_git(root: pathlib.Path, staged: bool = False, base: str | None = None) -> dict:
    """Summarize git status, diff stats, scopes, and recent commits in compact JSON."""
    if staged:
        diff_args = ["--staged"]
        mode = "staged"
    elif base:
        diff_args = [f"{base}...HEAD"]
        mode = f"range:{base}...HEAD"
    else:
        diff_args = ["HEAD"]
        mode = "working_tree"

    numstat = _git(["diff", "--numstat", *diff_args], root)
    name_status = _git(["diff", "--name-status", *diff_args], root)
    diff_text = _git(["diff", "--unified=0", *diff_args], root)
    recent_commits = _git(["log", "-n", "8", "--oneline"], root).splitlines()
    branch = _git(["rev-parse", "--abbrev-ref", "HEAD"], root)

    files: list[dict] = []
    scopes: Counter[str] = Counter()
    total_add = 0
    total_del = 0
    status_map = {}

    for line in name_status.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            status_map[parts[-1]] = parts[0]

    for line in numstat.splitlines():
        parts = line.split("\t")
        if len(parts) != 3:
            continue
        add_s, del_s, path = parts
        adds = int(add_s) if add_s.isdigit() else 0
        dels = int(del_s) if del_s.isdigit() else 0
        total_add += adds
        total_del += dels
        top = path.split("/")[0] if "/" in path else "root"
        scopes[top] += 1
        files.append(
            {
                "file": path,
                "status": status_map.get(path, "M"),
                "added": adds,
                "deleted": dels,
            }
        )

    breaking_signals = []
    for pat, label in [
        (r"BREAKING CHANGE", "explicit_breaking_change"),
        (r"^-\s*(def |class |export (?:function|const|class|type|interface) )", "removed_public_symbol"),
        (r"DROP TABLE|DROP COLUMN|ALTER TABLE", "schema_destructive_change"),
    ]:
        if re.search(pat, diff_text, re.MULTILINE):
            breaking_signals.append(label)

    issue_refs = sorted(set(re.findall(r"(?:#\d+|[A-Z]{2,8}-\d+)", diff_text + "\n" + branch)))[:10]
    file_paths = [f["file"] for f in files]

    return {
        "status": "ok",
        "skill": "git-automation",
        "mode": mode,
        "branch": branch,
        "suggested_type": _infer_type(file_paths, diff_text),
        "top_scopes": [s for s, _ in scopes.most_common(3)],
        "totals": {"files": len(files), "added": total_add, "deleted": total_del},
        "files": files[:25],
        "breaking_signals": breaking_signals,
        "issue_refs": issue_refs,
        "recent_commits": recent_commits,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compact git metadata extractor for commits, PRs, and changelogs")
    parser.add_argument("--root", default=".")
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--base", default=None, help="Base branch/commit for PR range (e.g. origin/main)")
    args = parser.parse_args()

    res = analyze_git(pathlib.Path(args.root).resolve(), staged=args.staged, base=args.base)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
