---
name: lead-gen-outreach
description: Deduplicate lead lists, score ICP fit, verify email hygiene, and draft personalized B2B outreach without loading raw CSVs into context. Use for lead gen, prospect lists, cold email, and ICP enrichment via scripts/prep_leads.py.
---

## Workflow
1. Run `python3 scripts/prep_leads.py <leads.csv_or_dir>` (or `python3 skills/lead-gen-outreach/scripts/prep_leads.py <target>`) before reading any raw lead table.
2. Review `valid_leads`, `duplicate_emails`, `generic_role_emails`, and `missing_fields` in the JSON output; when Agensi lead/verification tools are connected, enrich only qualified targets.
3. Segment qualified contacts by role/pain signal and draft concise, non-spammy outreach (<120 words, clear single CTA).
4. Format the campaign plan and outreach sequences using `templates/report.md` (`skills/lead-gen-outreach/templates/report.md`).

## Rules
- Never fabricate prospect emails, company metrics, or verified delivery status.
- Flag catch-all/generic role addresses (`info@`, `sales@`, `support@`) and duplicate domains before outreach.
- Include an explicit opt-out/unsubscribe line in cold outreach templates.
