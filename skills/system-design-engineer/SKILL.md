---
name: system-design-engineer
description: Design scalable, fault-tolerant distributed systems, data flows, capacity plans, and architecture trade-offs.
---

## Workflow
1. Run `python3 skills/system-design-engineer/scripts/preprocess.py <target>` before reading raw inputs.
2. Clarify functional requirements, scale targets (QPS, latency, storage, availability), and constraints.
3. Propose a high-level architecture (services, data stores, caches, queues), sharding/replication, and failure-handling strategies.
4. Format final output using `skills/system-design-engineer/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
- Keep designs grounded in explicit requirements, capacity estimates, and realistic trade-offs.
