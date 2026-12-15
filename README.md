# Low-Token, High-Output Agent Skills Framework

A complete, zero-dependency Python framework implementing **3-tier progressive disclosure**, **hard tool-output guards**, **multi-turn context compaction**, and **cross-provider routing** for Claude, Gemini, and OpenAI (ChatGPT/Codex).

## Quick Start

1. Link CLI entry points (Claude Code & Gemini CLI):
   ```bash
   bash setup_links.sh
   ```
2. Run the full automated test suite (verifies all skills, guards, compactor, router, and A/B benchmark):
   ```bash
   python3 -m unittest discover -s tests -v
   ```
3. Run the agent runner locally (offline mock mode by default, or live with your API key):
   ```bash
   # Offline end-to-end demo (no API key needed)
   python3 -m runtime.runner --provider mock --task "debug log sample.log"

   # Live with Claude, Gemini, or OpenAI (uses stdlib urllib, no SDK install required)
   ANTHROPIC_API_KEY=... python3 -m runtime.runner --provider claude --task "review PR"
   GEMINI_API_KEY=...    python3 -m runtime.runner --provider gemini --task "analyze csv data.csv"
   OPENAI_API_KEY=...    python3 -m runtime.runner --provider openai --task "debug log app.log"
   ```

## Architecture

- `AGENTS.md` — Compact global router (<250 tokens).
- `skills/_index.yaml` — Tier 1 skill registry (~25 tokens/skill) with `triggers` and `not_for`.
- `skills/<name>/` — Tier 2 `SKILL.md` + Tier 3 `scripts/`, `references/`, `templates/`.
- `runtime/router.py` — Deterministic Tier 1 -> Tier 2 skill matcher.
- `runtime/tool_guard.py` — Hard output truncation with `.tmp_outputs/` spill files.
- `runtime/compactor.py` — Collapses old tool outputs into 1-line stubs.
- `runtime/providers.py` — Zero-dependency HTTP adapters for Claude, Gemini, OpenAI, and Mock.
- `runtime/runner.py` — End-to-end agent loop combining routing, guards, compaction, and token tracking.
- `benchmark/compare.py` — A/B token & output-to-input ratio evaluator.
- `tests/test_all.py` — Full `unittest` suite covering every module and workflow.

## v2 Upgrades (Beating Ponytail + Graphify)

- **Token-Budgeted Incremental Code Graph:** `python3 skills/repo-map/scripts/code_graph.py query <symbol> --budget 600`
- **Mechanical Reuse-First Pre-Flight:** `python3 skills/minimal-code/scripts/reuse_check.py "<task>"`
- **Mechanical Diff-Bloat & Security Gate:** `python3 skills/minimal-code/scripts/diff_gate.py --staged`
- **Session-Budget MCP Server (`v2.0.0`):** Auto-tightens truncation caps once session usage crosses 70% of budget.
- **Head-to-Head Benchmark:** `python3 benchmark/suite.py`

## 112+ Profession & Engineering Skills

`skills/_index.yaml` includes **112 skills** across engineering, data, security, product, and executive roles:

- **Core:** `repo-map`, `minimal-code`, `code-review`, `data-analysis`, `log-debugger`
- **Engineering & Architecture:** `backend-dev`, `frontend-dev`, `fullstack-dev`, `mobile-dev`, `rust-dev`, `go-dev`, `python-dev`, `typescript-dev`, `react-dev`, `nextjs-dev`, `graphql-architect`, `grpc-dev`, `microservices-arch`
- **Cloud, Infra & Security:** `aws-architect`, `gcp-architect`, `azure-architect`, `terraform-iac`, `devops-sre`, `observability-sre`, `appsec-engineer`, `pentester`, `threat-modeler`, `soc2-compliance`
- **Data & AI:** `ml-engineer`, `data-engineer`, `prompt-engineer`, `rag-architect`, `fine-tuning-eng`, `mlops-engineer`, `dbt-engineer`, `spark-engineer`
- **QA, Product & Executive:** `qa-engineer`, `load-tester`, `a11y-auditor`, `product-manager`, `ui-ux-designer`, `tech-writer`, `ceo-advisor`, `cto-advisor`, `cfo-analyst`, `coo-ops`, `eng-manager`, `legal-counsel`, `people-ops`, `sales-exec`, `marketing-lead`, `customer-success`

Scaffold a new skill anytime:
```bash
python tools/new_skill.py <skill-slug> --summary "..." --triggers "a,b,c"
```

## Verified Local Benchmarks

- **Codebase Navigation (25-file repo):** `99.0%` input token reduction vs. raw file reads (`7,291 -> 75`), `99.3%` vs. unbudgeted graph (`10,074 -> 75`).
- **Log Debugging (`mock:log-debugger`):** `90.0%–97.7%` input token reduction vs. raw baseline.
