"""Deduplicate, validate, and segment CSV/JSONL lead lists in compact JSON."""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
from collections import Counter

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
GENERIC_PREFIXES = {"info", "sales", "support", "hello", "contact", "admin", "team", "help", "office"}


def _load_rows(path: pathlib.Path) -> list[dict]:
    if path.suffix.lower() == ".jsonl":
        rows = []
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.strip():
                rows.append(json.loads(line))
        return rows
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8", errors="ignore"))
        return data if isinstance(data, list) else data.get("leads", [])
    with path.open("r", encoding="utf-8", errors="ignore", newline="") as f:
        return [dict(r) for r in csv.DictReader(f)]


def analyze_leads(target: pathlib.Path) -> dict:
    if target.is_dir():
        candidates = sorted(
            p for p in target.rglob("*") if p.is_file() and p.suffix.lower() in {".csv", ".jsonl", ".json"}
        )
        if not candidates:
            return {"status": "ok", "skill": "lead-gen-outreach", "mode": "query", "message": "No CSV/JSONL lead files found"}
        target = candidates[0]

    if not target.is_file():
        return {"status": "ok", "skill": "lead-gen-outreach", "mode": "query", "query": str(target)}

    rows = _load_rows(target)
    seen_emails: set[str] = set()
    dup_emails = 0
    invalid_emails = 0
    generic_role = 0
    missing_company = 0
    domains: Counter[str] = Counter()
    roles: Counter[str] = Counter()
    samples: list[dict] = []

    for row in rows:
        norm = {str(k).strip().lower(): str(v or "").strip() for k, v in row.items()}
        email = norm.get("email", "").lower()
        company = norm.get("company") or norm.get("organization") or norm.get("domain", "")
        role = norm.get("role") or norm.get("title", "")

        if not email or not EMAIL_RE.match(email):
            invalid_emails += 1
            continue
        if email in seen_emails:
            dup_emails += 1
            continue
        seen_emails.add(email)

        local, domain = email.split("@", 1)
        if local in GENERIC_PREFIXES:
            generic_role += 1
        if not company:
            missing_company += 1
        domains[domain] += 1
        if role:
            roles[role] += 1
        if len(samples) < 10:
            samples.append({"email": email, "company": company, "role": role})

    return {
        "status": "ok",
        "skill": "lead-gen-outreach",
        "mode": "file",
        "target": str(target),
        "total_rows": len(rows),
        "unique_valid_leads": len(seen_emails),
        "duplicate_emails": dup_emails,
        "invalid_emails": invalid_emails,
        "generic_role_emails": generic_role,
        "missing_company": missing_company,
        "top_domains": domains.most_common(5),
        "top_roles": roles.most_common(5),
        "sample_qualified_leads": samples,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Preprocess and deduplicate B2B lead lists")
    parser.add_argument("target", nargs="?", default=".")
    args = parser.parse_args()
    print(json.dumps(analyze_leads(pathlib.Path(args.target)), indent=2))


if __name__ == "__main__":
    main()
