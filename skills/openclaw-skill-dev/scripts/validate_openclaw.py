"""Validate OpenClaw / AgentSkills skill directories, frontmatter, and hygiene."""

from __future__ import annotations

import argparse
import json
import pathlib
import re

NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")
SECRET_RE = re.compile(r"(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|api_key\s*[:=]\s*['\"][^'\"]+['\"])")
FORBIDDEN_EXTS = {".pyc", ".exe", ".dll", ".so", ".dylib", ".bin"}


def validate_skill_dir(skill_dir: pathlib.Path) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return {"skill": skill_dir.name, "valid": False, "errors": ["Missing SKILL.md"], "warnings": []}

    text = skill_md.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    name = ""
    description = ""
    has_openclaw_meta = "openclaw:" in text

    if len(lines) < 3 or lines[0].strip() != "---":
        errors.append("Missing YAML frontmatter opening '---'")
    else:
        end = next((i for i in range(1, min(len(lines), 35)) if lines[i].strip() == "---"), None)
        if end is None:
            errors.append("Unclosed YAML frontmatter '---'")
        else:
            fm = "\n".join(lines[1:end])
            m_name = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
            m_desc = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
            name = m_name.group(1).strip().strip("'\"") if m_name else ""
            description = m_desc.group(1).strip().strip("'\"") if m_desc else ""
            if not name or not NAME_RE.match(name):
                errors.append(f"Invalid or missing frontmatter name: {name!r}")
            elif name != skill_dir.name:
                warnings.append(f"Frontmatter name {name!r} differs from folder {skill_dir.name!r}")
            if not description:
                errors.append("Missing frontmatter description")
            elif len(description) > 160:
                warnings.append(f"Description length {len(description)} > 160 chars (OpenClaw CLI recommendation)")

    if not has_openclaw_meta:
        warnings.append("No metadata.openclaw block found (optional; add os/requires if CLI bins or env vars are needed)")

    file_count = 0
    for fp in sorted(skill_dir.rglob("*")):
        if not fp.is_file():
            continue
        file_count += 1
        if fp.name in {".DS_Store", "Thumbs.db"} or fp.suffix.lower() in FORBIDDEN_EXTS:
            errors.append(f"Forbidden artifact in bundle: {fp.relative_to(skill_dir)}")
        if fp.is_symlink():
            errors.append(f"Symlink not allowed in portable skill bundle: {fp.relative_to(skill_dir)}")
        try:
            body = fp.read_text(encoding="utf-8", errors="ignore")
            if SECRET_RE.search(body):
                errors.append(f"Potential hardcoded secret in {fp.relative_to(skill_dir)}")
        except OSError:
            pass

    return {
        "skill": name or skill_dir.name,
        "valid": len(errors) == 0,
        "files": file_count,
        "has_openclaw_metadata": has_openclaw_meta,
        "errors": errors,
        "warnings": warnings,
    }


def inspect_target(target: pathlib.Path) -> dict:
    if (target / "SKILL.md").exists():
        results = [validate_skill_dir(target)]
    elif target.is_dir():
        skill_dirs = sorted({p.parent for p in target.rglob("SKILL.md") if ".git" not in p.parts})
        results = [validate_skill_dir(d) for d in skill_dirs[:30]]
    else:
        return {"status": "error", "message": f"Target not found: {target}"}

    openclaw_cfg = target / "openclaw.json"
    cfg_info = {"present": openclaw_cfg.exists()}
    if openclaw_cfg.exists():
        try:
            parsed = json.loads(openclaw_cfg.read_text(encoding="utf-8"))
            cfg_info["extraDirs"] = parsed.get("skills", {}).get("load", {}).get("extraDirs", [])
        except Exception as exc:
            cfg_info["error"] = str(exc)

    return {
        "status": "ok",
        "skill": "openclaw-skill-dev",
        "target": str(target),
        "skills_checked": len(results),
        "valid_count": sum(1 for r in results if r["valid"]),
        "openclaw_json": cfg_info,
        "results": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate OpenClaw / AgentSkills SKILL.md directories")
    parser.add_argument("target", nargs="?", default=".")
    args = parser.parse_args()
    print(json.dumps(inspect_target(pathlib.Path(args.target).resolve()), indent=2))


if __name__ == "__main__":
    main()
