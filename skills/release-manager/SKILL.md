---
name: release-manager
description: Coordinate release checklists, semver, and rollback plans.
---

## Workflow
1. Run `python3 skills/release-manager/scripts/preprocess.py <target>` before reading raw inputs.
2. Format final output using `skills/release-manager/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
