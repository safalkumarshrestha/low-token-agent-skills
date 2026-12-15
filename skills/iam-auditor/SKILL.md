---
name: iam-auditor
description: Audit least-privilege roles, policies, and service accounts.
---

## Workflow
1. Run `python3 skills/iam-auditor/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/iam-auditor/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
