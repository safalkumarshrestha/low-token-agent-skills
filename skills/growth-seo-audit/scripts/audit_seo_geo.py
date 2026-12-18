"""Audit technical SEO, GEO (AI search readiness), robots.txt, and llms.txt in compact JSON."""

from __future__ import annotations

import argparse
import json
import pathlib
import re

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".next"}
AI_BOTS = ("GPTBot", "OAI-SearchBot", "ClaudeBot", "PerplexityBot", "Google-Extended")


def _audit_page(fp: pathlib.Path, root: pathlib.Path | None) -> dict:
    text = fp.read_text(encoding="utf-8", errors="ignore")
    rel = str(fp.relative_to(root) if root else fp).replace("\\", "/")
    has_title = bool(re.search(r"<title\b|generateMetadata|title:\s*['\"]", text, re.IGNORECASE))
    has_desc = bool(re.search(r'name=["\']description["\']|description:\s*["\']', text, re.IGNORECASE))
    has_canonical = bool(re.search(r'rel=["\']canonical["\']|alternates:\s*\{', text, re.IGNORECASE))
    has_h1 = bool(re.search(r"<h1\b|^#\s+", text, re.IGNORECASE | re.MULTILINE))
    has_jsonld = bool(re.search(r"application/ld\+json|schema\.org", text, re.IGNORECASE))

    missing = []
    if not has_title:
        missing.append("title")
    if not has_desc:
        missing.append("meta_description")
    if not has_canonical:
        missing.append("canonical")
    if not has_h1:
        missing.append("h1")
    if not has_jsonld:
        missing.append("json_ld")

    return {"file": rel, "missing": missing}


def run_audit(target: pathlib.Path) -> dict:
    if target.is_file():
        return {
            "status": "ok",
            "skill": "growth-seo-audit",
            "mode": "file",
            "pages": [_audit_page(target, None)],
        }

    if not target.is_dir():
        return {"status": "ok", "skill": "growth-seo-audit", "mode": "query", "query": str(target)}

    pages = []
    for fp in sorted(target.rglob("*")):
        if any(p in SKIP_DIRS for p in fp.parts) or not fp.is_file():
            continue
        if fp.suffix.lower() in {".html", ".tsx", ".jsx", ".astro", ".svelte"}:
            pages.append(_audit_page(fp, target))
            if len(pages) >= 25:
                break

    robots_files = [p for p in target.rglob("robots.txt") if not any(s in SKIP_DIRS for s in p.parts)]
    llms_files = [p for p in target.rglob("llms.txt") if not any(s in SKIP_DIRS for s in p.parts)]
    sitemap_files = [p for p in target.rglob("sitemap*.xml") if not any(s in SKIP_DIRS for s in p.parts)]

    blocked_ai_bots = []
    if robots_files:
        rtxt = robots_files[0].read_text(encoding="utf-8", errors="ignore")
        for bot in AI_BOTS:
            if re.search(rf"User-agent:\s*{re.escape(bot)}[\s\S]{{0,120}}Disallow:\s*/\s*$", rtxt, re.IGNORECASE | re.MULTILINE):
                blocked_ai_bots.append(bot)

    issues = [p for p in pages if p["missing"]]
    return {
        "status": "ok",
        "skill": "growth-seo-audit",
        "mode": "directory",
        "target": str(target),
        "pages_checked": len(pages),
        "pages_with_gaps": issues[:15],
        "geo_readiness": {
            "has_llms_txt": bool(llms_files),
            "has_sitemap_xml": bool(sitemap_files),
            "has_robots_txt": bool(robots_files),
            "blocked_ai_bots": blocked_ai_bots,
        },
        "checks": [
            "Ensure every indexable page has unique title, meta description, canonical, H1, and JSON-LD",
            "Verify llms.txt, sitemap.xml, and AI crawler policy match growth goals",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit technical SEO & AI search (GEO) readiness")
    parser.add_argument("target", nargs="?", default=".")
    args = parser.parse_args()
    print(json.dumps(run_audit(pathlib.Path(args.target).resolve()), indent=2))


if __name__ == "__main__":
    main()
