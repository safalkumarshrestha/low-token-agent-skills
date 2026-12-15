---
name: appsec-engineer
description: Audit auth, secrets, dependencies, and OWASP risks with minimal false positives.
---

## Workflow
1. Run `python3 skills/appsec-engineer/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/appsec-engineer/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
