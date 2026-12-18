---
name: growth-seo-audit
description: Audit technical SEO, AI search (GEO) citation readiness, and competitor growth teardowns with minimal token overhead. Use for SERP/GEO audits, llms.txt, JSON-LD, robots.txt AI crawler checks, and growth teardowns via scripts/audit_seo_geo.py.
---

## Workflow
1. Run `python3 scripts/audit_seo_geo.py <target_dir_or_file>` (or `python3 skills/growth-seo-audit/scripts/audit_seo_geo.py <target>`) before opening raw HTML/TSX/MD files.
2. Inspect `issues` (missing `<title>`, meta description, canonical, H1, JSON-LD, `llms.txt`, or blocked AI crawlers in `robots.txt`); when Agensi SERP/scraper tools are connected, pull live competitor pages only for flagged keyword gaps.
3. Recommend concrete next pages, internal links, structured data, and growth experiments grounded in observed gaps.
4. Format the audit using `templates/report.md` (`skills/growth-seo-audit/templates/report.md`).

## Rules
- Never fabricate search volume, SERP rankings, or competitor traffic numbers.
- Separate technical SEO blockers, GEO (AI citation) readiness, and content/growth opportunities.
- Cite exact `file:line` or URL evidence for every issue.
