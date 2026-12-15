---
name: gdpr-privacy
description: Audit PII handling, consent, retention, and deletion flows.
---

## Workflow
1. Run `python3 skills/gdpr-privacy/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/gdpr-privacy/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
