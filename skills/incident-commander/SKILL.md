---
name: incident-commander
description: Coordinate incident triage, mitigation, and status updates.
---

## Workflow
1. Run `python3 skills/incident-commander/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/incident-commander/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
