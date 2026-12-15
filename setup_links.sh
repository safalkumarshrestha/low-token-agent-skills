#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ln -sf AGENTS.md CLAUDE.md
ln -sf AGENTS.md GEMINI.md
echo "Linked CLAUDE.md and GEMINI.md -> AGENTS.md in $(pwd)"
