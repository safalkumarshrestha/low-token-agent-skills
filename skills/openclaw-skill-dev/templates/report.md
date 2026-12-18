## OpenClaw Skill Specification
- **Skill Slug**: `<skill-name>`
- **Target Path / Precedence**: `<workspace>/skills/` | `.agents/skills/` | `~/.agents/skills/`

## Validation Summary
- **Frontmatter (`name`, `description <=160 chars`, `metadata.openclaw`)**: <PASS / WARN / FAIL>
- **Required Bins / Env Vars**: `<bins>` / `<env>`
- **Bundle Hygiene (no secrets, symlinks, or binaries)**: <PASS / FAIL>

## Remediation & CLI Verification
1. `openclaw skills list`
2. `openclaw gateway restart` (if refreshing local edits)
