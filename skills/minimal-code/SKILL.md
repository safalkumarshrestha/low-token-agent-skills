---
name: minimal-code
description: Enforce reuse-first discovery and mechanical diff-bloat/security gates on every code edit.
---

## Workflow
1. **Pre-flight (Reuse Check):** Run `python3 skills/minimal-code/scripts/reuse_check.py "<task_keywords>" --root .` BEFORE writing new helpers or classes.
2. Reuse existing repo utilities or stdlib features wherever possible; write the smallest clean diff that solves the full problem without skipping validation or error handling.
3. **Post-flight (Diff Gate):** Run `python3 skills/minimal-code/scripts/diff_gate.py --staged` and fix any `FAIL` or `WARN` items (missing tests, security risks, or unnecessary bloat) before finishing.

## Rules
- Never add abstractions, wrappers, or dependencies for one-off logic.
- Every behavior change in core logic must update or add a test.
