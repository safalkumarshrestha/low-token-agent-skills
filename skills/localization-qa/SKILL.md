---
name: localization-qa
description: Verify translated UIs for truncation, encoding, and plurals.
---

## Workflow
1. Run `python3 skills/localization-qa/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/localization-qa/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
