---
name: finops-analyst
description: Audit cloud spend, idle resources, and cost anomalies.
---

## Workflow
1. Run `python3 skills/finops-analyst/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/finops-analyst/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
