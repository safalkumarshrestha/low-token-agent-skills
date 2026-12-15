import argparse
import ast
import hashlib
import json
import pathlib
import re
import sys

SKIP_DIRS = {".git", ".skill_cache", ".tmp_outputs", "__pycache__", "node_modules", ".venv", "venv", "dist", "build"}
POLYGLOT_RE = {
    ".js": re.compile(r"(?:export\s+)?(?:async\s+)?(?:function\s+([A-Za-z_]\w*)\s*\(([^)]*)\)|class\s+([A-Za-z_]\w*))"),
    ".ts": re.compile(r"(?:export\s+)?(?:async\s+)?(?:function\s+([A-Za-z_]\w*)\s*\(([^)]*)\)|class\s+([A-Za-z_]\w*))"),
    ".tsx": re.compile(r"(?:export\s+)?(?:async\s+)?(?:function\s+([A-Za-z_]\w*)\s*\(([^)]*)\)|class\s+([A-Za-z_]\w*))"),
    ".go": re.compile(r"func\s+(?:\([^)]*\)\s*)?([A-Za-z_]\w*)\s*\(([^)]*)\)"),
    ".sql": re.compile(r"CREATE\s+(?:OR\s+REPLACE\s+)?(?:TABLE|VIEW|FUNCTION)\s+([A-Za-z_][\w.]*)", re.IGNORECASE),
}


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def file_hash(path: pathlib.Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()[:12]


def parse_python(path: pathlib.Path, rel: str) -> dict:
    src = path.read_text(encoding="utf-8", errors="replace")
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return {"symbols": [], "calls": {}}

    symbols = []
    calls_by_sym: dict[str, list[str]] = {}

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            args = [a.arg for a in node.args.args]
            sig = f"def {node.name}({', '.join(args)})"
            symbols.append({"name": node.name, "kind": "func", "file": rel, "line": node.lineno, "sig": sig})
            called = set()
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call):
                    if isinstance(sub.func, ast.Name):
                        called.add(sub.func.id)
                    elif isinstance(sub.func, ast.Attribute):
                        called.add(sub.func.attr)
            calls_by_sym[node.name] = sorted(called)
        elif isinstance(node, ast.ClassDef):
            bases = [ast.unparse(b) for b in node.bases] if hasattr(ast, "unparse") else []
            sig = f"class {node.name}({', '.join(bases)})" if bases else f"class {node.name}"
            symbols.append({"name": node.name, "kind": "class", "file": rel, "line": node.lineno, "sig": sig})

    return {"symbols": symbols, "calls": calls_by_sym}


def parse_polyglot(path: pathlib.Path, rel: str, pattern: re.Pattern) -> dict:
    symbols = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        m = pattern.search(line)
        if m:
            groups = [g for g in m.groups() if g]
            name = groups[0]
            sig = line.strip()[:100]
            symbols.append({"name": name, "kind": "symbol", "file": rel, "line": lineno, "sig": sig})
    return {"symbols": symbols, "calls": {}}


def build_or_update_graph(root: pathlib.Path) -> tuple[dict, dict]:
    cache_dir = root / ".skill_cache"
    cache_file = cache_dir / "graph.json"
    prev = json.loads(cache_file.read_text(encoding="utf-8")) if cache_file.exists() else {"files": {}}
    prev_files: dict = prev.get("files", {})
    new_files: dict = {}
    stats = {"indexed": 0, "cached": 0}

    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        suffix = path.suffix.lower()
        if suffix != ".py" and suffix not in POLYGLOT_RE:
            continue
        rel = str(path.relative_to(root))
        h = file_hash(path)
        if rel in prev_files and prev_files[rel].get("hash") == h:
            new_files[rel] = prev_files[rel]
            stats["cached"] += 1
        else:
            parsed = parse_python(path, rel) if suffix == ".py" else parse_polyglot(path, rel, POLYGLOT_RE[suffix])
            new_files[rel] = {"hash": h, **parsed}
            stats["indexed"] += 1

    graph = {"files": new_files}
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache_file.write_text(json.dumps(graph, indent=2), encoding="utf-8")
    return graph, stats


def query_graph(root: pathlib.Path, term: str, budget_tokens: int = 600) -> dict:
    graph, stats = build_or_update_graph(root)
    all_symbols = []
    callers_map: dict[str, set[str]] = {}

    for fdata in graph["files"].values():
        all_symbols.extend(fdata.get("symbols", []))
        for caller, callees in fdata.get("calls", {}).items():
            for callee in callees:
                callers_map.setdefault(callee, set()).add(caller)

    term_l = term.lower()
    term_words = set(re.findall(r"[a-z0-9]+", term_l))

    scored = []
    for sym in all_symbols:
        name_l = sym["name"].lower()
        file_l = sym["file"].lower()
        score = 0
        if name_l == term_l:
            score += 10
        elif name_l.startswith(term_l):
            score += 6
        elif term_l in name_l or term_l in file_l:
            score += 4
        sym_words = set(re.findall(r"[a-z0-9]+", name_l + " " + file_l))
        score += len(term_words & sym_words) * 2
        if score > 0:
            scored.append((score, sym))

    scored.sort(key=lambda x: (-x[0], x[1]["file"], x[1]["line"]))

    packed = []
    used_tokens = 35  # JSON envelope overhead
    for _, sym in scored:
        entry = {
            "symbol": sym["name"],
            "loc": f"{sym['file']}:{sym['line']}",
            "sig": sym["sig"],
            "callers": sorted(callers_map.get(sym["name"], set()))[:5],
            "callees": graph["files"][sym["file"]].get("calls", {}).get(sym["name"], [])[:5],
        }
        entry_tokens = estimate_tokens(json.dumps(entry))
        if used_tokens + entry_tokens > budget_tokens and packed:
            break
        packed.append(entry)
        used_tokens += entry_tokens

    return {
        "query": term,
        "budget_tokens": budget_tokens,
        "estimated_tokens": used_tokens,
        "cache_stats": stats,
        "matches": packed,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-dependency token-budgeted incremental code graph")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_idx = sub.add_parser("index")
    p_idx.add_argument("--root", default=".")

    p_q = sub.add_parser("query")
    p_q.add_argument("term")
    p_q.add_argument("--root", default=".")
    p_q.add_argument("--budget", type=int, default=600)

    args = parser.parse_args()
    root = pathlib.Path(args.root).resolve()

    if args.cmd == "index":
        graph, stats = build_or_update_graph(root)
        sym_count = sum(len(f.get("symbols", [])) for f in graph["files"].values())
        print(json.dumps({"files": len(graph["files"]), "symbols": sym_count, **stats}, indent=2))
    elif args.cmd == "query":
        print(json.dumps(query_graph(root, args.term, budget_tokens=args.budget), indent=2))


if __name__ == "__main__":
    main()
