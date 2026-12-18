---
name: test-generator
description: Auto-detect project test frameworks and generate minimal, idiomatic unit and integration tests. Use when writing tests for pytest, unittest, vitest, jest, go test, or cargo test via scripts/detect_tests.py first.
---

## Workflow
1. Run `python3 scripts/detect_tests.py <target_path>` (or `python3 skills/test-generator/scripts/detect_tests.py <target_path>` from repo root) before scanning files manually.
2. Read the detected `framework`, `test_command`, `existing_test_samples`, and `target_symbols` from script JSON.
3. Inspect only the target function/class implementation and 1 matching existing test file to mirror project fixtures and assertions.
4. Write focused tests covering happy path, boundary inputs, and error/edge cases, then run `test_command` and format summary with `templates/report.md`.

## Rules
- Match the repository's detected test framework and naming conventions; never add new test dependencies unnecessarily.
- Assert behavior and invariants cleanly; avoid `sleep()` waits or brittle mock-only assertions that skip real logic.
- Report exact command output and pass/fail counts after running tests.
