---
name: postmortem-writer
description: Write blameless postmortems with root cause and action items.
---

## Workflow
1. Run `python3 skills/postmortem-writer/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/postmortem-writer/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
