---
name: human-reviewer
description: Perform human-in-the-loop quality, tone, accuracy, and edge-case review on agent outputs.
---

## Workflow
1. Run `python3 skills/human-reviewer/scripts/preprocess.py <target>` before reading raw inputs.
2. Check the output against user intent, factual accuracy, tone, clarity, and edge cases; flag any gaps or hallucinations.
3. Format final output using `skills/human-reviewer/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
- Never rubber-stamp unverified claims; prioritize correctness, safety, and UX over nitpicks.
