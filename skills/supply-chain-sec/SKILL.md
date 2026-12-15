---
name: supply-chain-sec
description: Audit dependencies, lockfiles, and CI provenance.
---

## Workflow
1. Run `python3 skills/supply-chain-sec/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/supply-chain-sec/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
