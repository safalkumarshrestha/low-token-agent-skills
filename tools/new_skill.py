import argparse
import pathlib
import re

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def scaffold_skill(repo_root: pathlib.Path, name: str, summary: str, triggers: list[str], not_for: list[str]) -> pathlib.Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,40}", name):
        raise ValueError("Skill name must be lowercase alphanumeric + hyphens (2-41 chars).")

    skill_dir = repo_root / "skills" / name
    if skill_dir.exists():
        raise FileExistsError(f"Skill already exists: {skill_dir}")

    (skill_dir / "scripts").mkdir(parents=True)
    (skill_dir / "templates").mkdir(parents=True)
    (skill_dir / "references").mkdir(parents=True)

    (skill_dir / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {summary}\n---\n\n"
        f"## Workflow\n"
        f"1. Run `python3 skills/{name}/scripts/preprocess.py <target>` before reading raw inputs.\n"
        f"2. Format final output using `skills/{name}/templates/report.md`.\n\n"
        f"## Rules\n"
        f"- Keep prompt input compact; rely on script JSON output.\n",
        encoding="utf-8",
    )
    (skill_dir / "scripts" / "preprocess.py").write_text(
        "import json, sys\n\n"
        "def main() -> None:\n"
        "    print(json.dumps({'status': 'ok', 'args': sys.argv[1:]}, indent=2))\n\n"
        "if __name__ == '__main__':\n"
        "    main()\n",
        encoding="utf-8",
    )
    title = name.replace("-", " ").title()
    (skill_dir / "templates" / "report.md").write_text(
        f"## {title} Scope\n- **Objective**: {summary}\n- **Inputs / Target**: <files, services, or parameters>\n\n"
        f"## Findings & Design\n- <Key analysis, implementation, or audit findings>\n\n"
        f"## Next Steps\n1. <Concrete action item>\n",
        encoding="utf-8",
    )

    index_path = repo_root / "skills" / "_index.yaml"
    entry = (
        f"\n  - name: {name}\n"
        f"    path: skills/{name}/SKILL.md\n"
        f"    triggers: [{', '.join(triggers)}]\n"
        f"    not_for: [{', '.join(not_for)}]\n"
        f"    summary: {summary}\n"
    )
    with index_path.open("a", encoding="utf-8") as f:
        f.write(entry)

    return skill_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a new low-token 3-tier skill")
    parser.add_argument("name", help="Skill slug (e.g. api-audit)")
    parser.add_argument("--summary", required=True, help="1-line skill summary")
    parser.add_argument("--triggers", required=True, help="Comma-separated trigger phrases")
    parser.add_argument("--not-for", default="", help="Comma-separated exclusions")
    args = parser.parse_args()

    triggers = [t.strip() for t in args.triggers.split(",") if t.strip()]
    not_for = [n.strip() for n in args.not_for.split(",") if n.strip()]
    skill_dir = scaffold_skill(REPO_ROOT, args.name, args.summary, triggers, not_for)
    print(f"Created skill at {skill_dir} and registered in skills/_index.yaml")


if __name__ == "__main__":
    main()
