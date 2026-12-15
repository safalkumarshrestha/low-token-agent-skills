---
name: email-deliverability
description: Configure SPF, DKIM, DMARC, and transactional templates.
---

## Workflow
1. Run `python3 skills/email-deliverability/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/email-deliverability/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
