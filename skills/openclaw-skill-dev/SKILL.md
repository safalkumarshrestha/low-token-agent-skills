---
name: openclaw-skill-dev
description: Build, validate, and package OpenClaw and AgentSkills SKILL.md bundles with clean frontmatter, metadata.openclaw requirements, and zero secret leaks. Use when authoring or debugging OpenClaw skills via scripts/validate_openclaw.py.
---

## Workflow
1. Run `python3 scripts/validate_openclaw.py <skill_or_workspace_dir>` (or `python3 skills/openclaw-skill-dev/scripts/validate_openclaw.py <target>`) before inspecting files.
2. Fix any `errors` in YAML frontmatter (`name` slug, concise `description` <=160 chars, `metadata.openclaw.requires.bins/env`, OS constraints) and remove hardcoded secrets or binaries.
3. Verify precedence placement (`<workspace>/skills/`, `.agents/skills/`, `~/.agents/skills/`, or `openclaw.json` `skills.load.extraDirs`) and check `openclaw skills list` / `openclaw gateway restart` when testing locally.
4. Format the audit or design deliverable using `templates/report.md` (`skills/openclaw-skill-dev/templates/report.md`).

## Rules
- Never hardcode API keys or tokens in `SKILL.md` or `scripts/`; declare them under `metadata.openclaw.requires.env`.
- Keep `SKILL.md` actionable, self-contained, and free of undisclosed network calls or `.DS_Store`/compiled artifacts.
