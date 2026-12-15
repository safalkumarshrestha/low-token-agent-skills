---
name: fuzz-tester
description: Write property-based and fuzz tests for parsers and APIs.
---

## Workflow
1. Run `python3 skills/fuzz-tester/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/fuzz-tester/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
