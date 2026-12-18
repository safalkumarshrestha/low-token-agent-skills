"""Package skills into Agensi.io-compatible .zip bundles (<=100 files, <=5 MB each)."""

from __future__ import annotations

import argparse
import pathlib
import zipfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
DEFAULT_OUT_DIR = REPO_ROOT / "dist" / "agensi"

MAX_FILES_PER_ZIP = 100
MAX_BYTES_PER_ZIP = 5 * 1024 * 1024
SKIP_PARTS = {"__pycache__", ".pytest_cache", ".skill_cache", ".tmp_outputs", ".git"}
SKIP_SUFFIXES = {".pyc", ".pyo"}

PACKS: dict[str, dict] = {
    "01-core-engineering-pack": {
        "title": "Core Low-Token Engineering Pack",
        "description": "Code graph navigation, minimal-diff gates, PR review, log triage, CSV profiling, and core language engineering skills.",
        "skills": [
            "repo-map", "minimal-code", "code-review", "log-debugger", "data-analysis",
            "backend-dev", "fullstack-dev", "python-dev", "typescript-dev", "go-dev",
            "rust-dev", "csharp-dotnet-dev", "java-spring-dev", "cli-architect",
            "sdk-designer", "system-design-engineer",
        ],
    },
    "02-frontend-ui-design-pack": {
        "title": "Frontend, UI/UX, Motion & Accessibility Pack",
        "description": "React, Next.js, Vue, Svelte, Tailwind, mobile, browser extensions, WCAG 2.2 accessibility, design systems, motion, i18n, and web perf.",
        "skills": [
            "frontend-dev", "react-dev", "nextjs-dev", "vue-dev", "svelte-dev",
            "tailwind-stylist", "mobile-dev", "browser-ext-dev", "a11y-auditor",
            "ui-ux-designer", "graphics-designer", "animator", "motion-designer",
            "i18n-specialist", "localization-qa", "seo-specialist", "web-perf",
            "pdf-generator",
        ],
    },
    "03-cloud-devops-sre-pack": {
        "title": "Cloud, DevOps, IaC & SRE Pack",
        "description": "AWS, GCP, Azure, Terraform, Ansible, Linux, networking, observability, incident command, FinOps, chaos, releases, and migrations.",
        "skills": [
            "aws-architect", "gcp-architect", "azure-architect", "terraform-iac",
            "ansible-ops", "devops-sre", "linux-admin", "network-engineer",
            "observability-sre", "incident-commander", "finops-analyst", "chaos-engineer",
            "release-manager", "monorepo-arch", "migration-specialist",
            "postmortem-writer", "caching-specialist",
        ],
    },
    "04-security-compliance-pack": {
        "title": "AppSec, Cloud Security & Compliance Pack",
        "description": "AppSec, OAuth/OIDC/RBAC, container security, cryptography, IAM audits, pentesting, threat modeling, Web3 audits, SOC 2, GDPR, and legal review.",
        "skills": [
            "appsec-engineer", "auth-specialist", "container-sec", "crypto-engineer",
            "gdpr-privacy", "iam-auditor", "pentester", "soc2-compliance",
            "supply-chain-sec", "threat-modeler", "web3-auditor", "legal-counsel",
        ],
    },
    "05-data-ai-ml-pack": {
        "title": "Data Engineering, Analytics & AI/ML Pack",
        "description": "SQL/ETL, dbt, Spark, data viz, A/B testing, growth analytics, ML/MLOps, feature engineering, fine-tuning, prompts, RAG, and vector/search DBs.",
        "skills": [
            "data-engineer", "dbt-engineer", "spark-engineer", "data-viz",
            "ab-testing", "growth-analyst", "ml-engineer", "mlops-engineer",
            "feature-eng", "fine-tuning-eng", "prompt-engineer", "rag-architect",
            "vector-db-eng", "search-engineer", "gis-engineer",
        ],
    },
    "06-qa-architecture-specialized-pack": {
        "title": "QA, Distributed Systems & Specialized Eng Pack",
        "description": "QA, contract/fuzz/load/visual testing, HITL review, ADRs, GraphQL, gRPC, microservices, queues, WebSockets, FSMs, compilers, embedded, payments, and robotics.",
        "skills": [
            "qa-engineer", "contract-tester", "fuzz-tester", "load-tester",
            "visual-regression", "human-reviewer", "support-triage", "adr-author",
            "graphql-architect", "grpc-dev", "microservices-arch", "queue-engineer",
            "websocket-dev", "state-machine-dev", "compiler-dev", "embedded-dev",
            "game-dev", "media-engineer", "payments-dev", "robotics-dev",
            "scraper-engineer", "email-deliverability",
        ],
    },
    "07-product-exec-ops-pack": {
        "title": "Product, Docs, Management & Executive Pack",
        "description": "Product specs, technical writing, agile, OKRs, onboarding, OSS maintenance, and CEO/CTO/CFO/COO/EM/People/Sales/Marketing/CS playbooks.",
        "skills": [
            "product-manager", "tech-writer", "agile-coach", "okr-planner",
            "onboarding-guide", "oss-maintainer", "ceo-advisor", "cto-advisor",
            "cfo-analyst", "coo-ops", "eng-manager", "people-ops",
            "tech-recruiter", "sales-exec", "marketing-lead", "customer-success",
        ],
    },
    "08-agensi-high-demand-pack": {
        "title": "Git Automation, Test Gen, OpenClaw, Growth & Storytelling Pack",
        "description": "High-demand developer, growth, and storytelling workflows: Conventional Commits/PRs/changelogs, auto-detected test generation, OpenClaw skill validation, B2B lead hygiene, SEO/GEO audits, and grandfather-style oral storytelling.",
        "skills": [
            "git-automation", "test-generator", "openclaw-skill-dev",
            "lead-gen-outreach", "growth-seo-audit", "grandfather-storytelling",
        ],
    },
}


def validate_skill_md(skill_dir: pathlib.Path) -> tuple[str, str]:
    """Verify SKILL.md has YAML frontmatter with non-empty name and description."""
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        raise FileNotFoundError(f"Missing SKILL.md in {skill_dir}")
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) < 4 or lines[0].strip() != "---":
        raise ValueError(f"Missing YAML frontmatter start in {skill_md}")
    end_idx = None
    for idx in range(1, min(len(lines), 20)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError(f"Unclosed YAML frontmatter in {skill_md}")
    meta = {}
    for line in lines[1:end_idx]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    if not meta.get("name") or not meta.get("description"):
        raise ValueError(f"Frontmatter must define name and description in {skill_md}")
    return meta["name"], meta["description"]


def _collect_skill_files(skill_dir: pathlib.Path) -> list[pathlib.Path]:
    files = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_PARTS for part in path.parts):
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        files.append(path)
    return files


def validate_pack_coverage(skills_dir: pathlib.Path = SKILLS_DIR) -> None:
    """Ensure PACKS covers every skill in skills/ exactly once."""
    actual = {p.name for p in skills_dir.iterdir() if p.is_dir()}
    listed: list[str] = []
    for pack in PACKS.values():
        listed.extend(pack["skills"])
    if len(listed) != len(set(listed)):
        raise ValueError("Duplicate skill in PACKS definition")
    missing = sorted(actual - set(listed))
    extra = sorted(set(listed) - actual)
    if missing or extra:
        raise ValueError(f"PACKS mismatch: missing={missing}, extra={extra}")


def build_packs(
    skills_dir: pathlib.Path = SKILLS_DIR,
    out_dir: pathlib.Path = DEFAULT_OUT_DIR,
    include_individual: bool = False,
) -> list[dict]:
    """Create validated Agensi-compatible .zip packs and MANIFEST.md."""
    validate_pack_coverage(skills_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    summaries: list[dict] = []

    for slug, pack in PACKS.items():
        zip_path = out_dir / f"{slug}.zip"
        file_count = 0
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            readme_lines = [
                f"# {pack['title']}",
                "",
                pack["description"],
                "",
                "## Included Skills",
            ]
            for skill_name in pack["skills"]:
                sdir = skills_dir / skill_name
                _, desc = validate_skill_md(sdir)
                readme_lines.append(f"- `{skill_name}`: {desc}")
                for fp in _collect_skill_files(sdir):
                    arcname = f"{skill_name}/{fp.relative_to(sdir).as_posix()}"
                    zf.write(fp, arcname=arcname)
                    file_count += 1
            zf.writestr("README.md", "\n".join(readme_lines) + "\n")
            file_count += 1

        size_bytes = zip_path.stat().st_size
        if file_count > MAX_FILES_PER_ZIP:
            raise ValueError(f"{zip_path.name} has {file_count} files (max {MAX_FILES_PER_ZIP})")
        if size_bytes > MAX_BYTES_PER_ZIP:
            raise ValueError(f"{zip_path.name} is {size_bytes} bytes (max {MAX_BYTES_PER_ZIP})")

        summaries.append(
            {
                "pack": slug,
                "title": pack["title"],
                "zip": zip_path.name,
                "skills": len(pack["skills"]),
                "files": file_count,
                "bytes": size_bytes,
            }
        )

    if include_individual:
        indiv_dir = out_dir / "individual"
        indiv_dir.mkdir(parents=True, exist_ok=True)
        for sdir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            validate_skill_md(sdir)
            zpath = indiv_dir / f"{sdir.name}.zip"
            with zipfile.ZipFile(zpath, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                for fp in _collect_skill_files(sdir):
                    zf.write(fp, arcname=f"{sdir.name}/{fp.relative_to(sdir).as_posix()}")

    manifest = [
        "# Agensi.io Skill Packs Manifest",
        "",
        "Upload any pack `.zip` below at `https://www.agensi.io/dashboard/submit` (or `https://www.agensi.io/dashboard#my-skills`).",
        "Each pack complies with Agensi's <=100 files and <=5 MB per-ZIP limits and excludes `__pycache__`.",
        "",
        "| Pack ZIP | Title | Skills | Files | Size (KB) |",
        "|---|---|---:|---:|---:|",
    ]
    for s in summaries:
        manifest.append(f"| `{s['zip']}` | {s['title']} | {s['skills']} | {s['files']} | {s['bytes'] / 1024:.1f} |")
    (out_dir / "MANIFEST.md").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Agensi.io-compatible skill pack ZIPs")
    parser.add_argument("--out", default=str(DEFAULT_OUT_DIR))
    parser.add_argument("--individual", action="store_true", help="Also write individual <skill>.zip files")
    args = parser.parse_args()
    summaries = build_packs(out_dir=pathlib.Path(args.out), include_individual=args.individual)
    for s in summaries:
        print(f"{s['zip']}: {s['skills']} skills, {s['files']} files, {s['bytes'] / 1024:.1f} KB")


if __name__ == "__main__":
    main()
