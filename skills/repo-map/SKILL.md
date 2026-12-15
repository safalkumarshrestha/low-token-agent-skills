---
name: repo-map
description: Navigate codebases via a local incremental AST graph with strict token budgets.
---

## Workflow
1. Run `python3 skills/repo-map/scripts/code_graph.py query "<symbol_or_topic>" --root . --budget 600`.
2. Read ONLY the exact `file:line` definitions or callers returned by the graph query.
3. Never scan or read full directories when the graph already resolves dependencies.

## Rules
- Keep `--budget` between 400 and 800 tokens per query.
- Re-indexing is automatic and incremental (unchanged files are skipped via SHA-1 hash).
