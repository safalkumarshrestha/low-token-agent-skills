# Agent Operating Rules

## Skill Loading (Strict)
1. Check `skills/_index.yaml` first for every task.
2. Read ONLY the single matching skill's `SKILL.md`. Never preload unrelated skills.
3. Run scripts in `skills/<name>/scripts/` to filter or aggregate data before opening raw files.
4. Load `references/` only when a condition in `SKILL.md` explicitly triggers it.

## Token Discipline
- Never read files >300 lines in full; inspect headers, grep targeted patterns, or run a script.
- Cap raw command output; if truncated, grep the saved temp file instead of re-running verbosely.
- After each milestone, update `state/session_state.json` with completed items, active files, and next step.
- Follow `templates/` verbatim when present; omit conversational filler.
