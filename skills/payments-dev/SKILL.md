---
name: payments-dev
description: Integrate Stripe/payment webhooks with idempotency.
---

## Workflow
1. Run `python3 skills/payments-dev/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/payments-dev/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
