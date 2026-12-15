---
name: data-analysis
description: Profile and analyze CSV datasets using a local script instead of loading raw rows into context.
---

## Workflow
1. Run `python3 skills/data-analysis/scripts/profile_csv.py <path_to_csv>`.
2. Do NOT open the raw CSV unless inspecting a specific anomalous row returned by the script.
3. Format insights using `skills/data-analysis/templates/analysis_report.md`.

## Rules
- Report exact counts, null rates, and min/median/max ranges from script output.
- Highlight anomalies or data-quality blockers before recommendations.
