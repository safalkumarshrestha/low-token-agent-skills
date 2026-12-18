---
name: git-automation
description: Generate Conventional Commits, PR descriptions, and changelogs from git diffs with minimal tokens. Use when writing commit messages, PR summaries, or release changelogs via scripts/git_prep.py before reading raw diffs.
---

## Workflow
1. Run `python3 scripts/git_prep.py --staged` (or `python3 skills/git-automation/scripts/git_prep.py --staged`; omit `--staged` for branch diff against `main`) before reading raw diffs.
2. Derive commit type (`feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `build`, `ci`) and scope from `suggested_type`, `top_scopes`, and file stats.
3. Only inspect specific diff hunks if `breaking_signals` is non-empty or a changed file's purpose is ambiguous.
4. Format the deliverable using `templates/report.md` (`skills/git-automation/templates/report.md`).

## Rules
- Keep commit subject <=72 chars in imperative mood; explain *why* in the body only when non-obvious.
- Never fabricate ticket IDs, test results, or unverified breaking changes.
- Group PR changes by area (`Core`, `Tests`, `Docs`, `Config`) and include exact test commands run.
