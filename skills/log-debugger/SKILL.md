---
name: log-debugger
description: Deduplicate and rank errors from large log files before root-cause analysis.
---

## Workflow
1. Run `python3 skills/log-debugger/scripts/filter_logs.py <path_to_log> --top 15`.
2. Inspect source code only for the top 1–3 recurring stack frames.
3. Deliver diagnosis using `skills/log-debugger/templates/debug_report.md`.

## Rules
- Never read full log files directly.
- Separate root cause from cascading secondary errors.
