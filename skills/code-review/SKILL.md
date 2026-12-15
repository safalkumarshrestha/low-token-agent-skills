---
name: code-review
description: Audit git diffs for bugs, security risks, and regressions with minimal token overhead.
---

## Workflow
1. Run `python3 skills/code-review/scripts/diff_summary.py --staged` (omit `--staged` for `HEAD~1..HEAD`).
2. Inspect only files flagged with risk signals or >40 changed lines.
3. If `risk_signals` is non-empty, read `skills/code-review/references/security_rules.md`.
4. Format the response using `skills/code-review/templates/review_report.md`.

## Rules
- Cite exact `file:line` locations for every finding.
- Skip formatting nitpicks already handled by linters.
- Rank findings: Critical, Major, Minor.
