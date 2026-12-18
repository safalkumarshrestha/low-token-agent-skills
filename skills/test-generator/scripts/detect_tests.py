"""Auto-detect test framework, existing test conventions, and target symbols in compact JSON."""

from __future__ import annotations

import argparse
import json
import pathlib
import re

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".pytest_cache"}


def detect_framework(root: pathlib.Path) -> dict:
    """Identify primary test framework and runner command from project config and files."""
    pyproject = root / "pyproject.toml"
    pkg_json = root / "package.json"
    go_mod = root / "go.mod"
    cargo_toml = root / "Cargo.toml"

    if pkg_json.exists():
        text = pkg_json.read_text(encoding="utf-8", errors="ignore")
        if '"vitest"' in text:
            return {"framework": "vitest", "test_command": "npx vitest run", "language": "ts/js"}
        if '"jest"' in text:
            return {"framework": "jest", "test_command": "npx jest", "language": "ts/js"}
        if '"playwright"' in text:
            return {"framework": "playwright", "test_command": "npx playwright test", "language": "ts/js"}

    if pyproject.exists() or (root / "pytest.ini").exists():
        py_cfg = pyproject.read_text(encoding="utf-8", errors="ignore") if pyproject.exists() else ""
        if "pytest" in py_cfg or (root / "pytest.ini").exists() or (root / "conftest.py").exists():
            return {"framework": "pytest", "test_command": "pytest -q", "language": "python"}

    if go_mod.exists():
        return {"framework": "go-test", "test_command": "go test ./...", "language": "go"}
    if cargo_toml.exists():
        return {"framework": "cargo-test", "test_command": "cargo test", "language": "rust"}

    # Fallback scan by test filenames
    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts) or not p.is_file():
            continue
        name = p.name.lower()
        if name.startswith("test_") and name.endswith(".py"):
            content = p.read_text(encoding="utf-8", errors="ignore")[:1000]
            if "unittest" in content:
                return {"framework": "unittest", "test_command": "python -m unittest discover -s tests -v", "language": "python"}
            return {"framework": "pytest", "test_command": "pytest -q", "language": "python"}
        if ".test." in name or ".spec." in name:
            return {"framework": "jest/vitest", "test_command": "npm test", "language": "ts/js"}
    return {"framework": "unknown", "test_command": "", "language": "unknown"}


def extract_symbols(target: pathlib.Path) -> list[dict]:
    """Extract function/class definitions from a file or directory for test targeting."""
    sym_re = re.compile(
        r"^\s*(?:async\s+def|def|class|export\s+(?:async\s+)?function|function|pub\s+fn|fn|func)\s+([A-Za-z_][A-Za-z0-9_]*)"
    )
    files = [target] if target.is_file() else sorted(target.rglob("*"))
    symbols: list[dict] = []
    for fp in files:
        if any(part in SKIP_DIRS for part in fp.parts) or not fp.is_file():
            continue
        if fp.suffix.lower() not in {".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs"}:
            continue
        if "test" in fp.name.lower() or "spec" in fp.name.lower():
            continue
        try:
            lines = fp.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        rel = str(fp.relative_to(target) if target.is_dir() else fp.name).replace("\\", "/")
        for idx, line in enumerate(lines, start=1):
            m = sym_re.match(line)
            if m:
                symbols.append({"symbol": m.group(1), "loc": f"{rel}:{idx}", "sig": line.strip()[:100]})
                if len(symbols) >= 25:
                    return symbols
    return symbols


def run_detect(target_str: str, root_str: str | None = None) -> dict:
    target = pathlib.Path(target_str).resolve()
    root = pathlib.Path(root_str).resolve() if root_str else (target.parent if target.is_file() else target)
    fw = detect_framework(root)
    existing_tests = []
    for p in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in p.parts) or not p.is_file():
            continue
        nl = p.name.lower()
        if nl.startswith("test_") or nl.endswith(("_test.py", "_test.go", ".test.ts", ".test.tsx", ".spec.ts", ".test.js")):
            existing_tests.append(str(p.relative_to(root)).replace("\\", "/"))
            if len(existing_tests) >= 12:
                break

    return {
        "status": "ok",
        "skill": "test-generator",
        "root": str(root),
        **fw,
        "existing_test_samples": existing_tests,
        "target_symbols": extract_symbols(target),
        "checks": [
            "Mirror existing fixture/assertion style from existing_test_samples",
            "Cover happy path, boundary values, and failure/error handling",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Auto-detect test framework and extract target symbols")
    parser.add_argument("target", nargs="?", default=".")
    parser.add_argument("--root", default=None)
    args = parser.parse_args()
    print(json.dumps(run_detect(args.target, args.root), indent=2))


if __name__ == "__main__":
    main()
