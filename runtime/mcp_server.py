import json
import pathlib
import subprocess
import sys

from runtime.providers import estimate_tokens
from runtime.router import parse_index_yaml
from runtime.tool_guard import guard_output

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class SessionBudget:
    def __init__(self, limit_tokens: int = 12000):
        self.limit_tokens = limit_tokens
        self.used_tokens = 0

    def record_and_guard(self, text: str, tmp_dir: pathlib.Path, guard: bool = True) -> str:
        if not guard:
            self.used_tokens += estimate_tokens(text)
            return text
        ratio = self.used_tokens / max(1, self.limit_tokens)
        # Tighten caps automatically once session crosses 70% of budget
        max_lines, max_chars = (55, 2400) if ratio >= 0.7 else (120, 6000)
        guarded = guard_output(text, max_lines=max_lines, max_chars=max_chars, tmp_dir=tmp_dir)
        self.used_tokens += estimate_tokens(guarded)
        return guarded


def _tools_schema() -> list[dict]:
    return [
        {
            "name": "list_skills",
            "description": "List available Tier-1 skills with triggers and short summaries.",
            "inputSchema": {"type": "object", "properties": {}},
        },
        {
            "name": "load_skill",
            "description": "Load a single skill's Tier-2 SKILL.md instructions by name.",
            "inputSchema": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]},
        },
        {
            "name": "query_code_graph",
            "description": "Query the incremental local AST code graph with a hard token budget.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "term": {"type": "string"},
                    "root": {"type": "string"},
                    "budget_tokens": {"type": "integer"},
                },
                "required": ["term"],
            },
        },
        {
            "name": "reuse_check",
            "description": "Pre-flight check: surface existing repo helpers to reuse before writing new code.",
            "inputSchema": {
                "type": "object",
                "properties": {"task": {"type": "string"}, "root": {"type": "string"}},
                "required": ["task"],
            },
        },
        {
            "name": "diff_gate",
            "description": "Post-flight gate: check git diff for bloat, missing tests, and security risks.",
            "inputSchema": {"type": "object", "properties": {"staged": {"type": "boolean"}}},
        },
        {
            "name": "run_skill_script",
            "description": "Run any skill's Tier-3 preprocessing script with automatic session-budget truncation.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "skill": {"type": "string"},
                    "script": {"type": "string"},
                    "args": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["skill", "script"],
            },
        },
    ]


def handle_request(req: dict, budget: SessionBudget, repo_root: pathlib.Path = REPO_ROOT) -> dict | None:
    method = req.get("method")
    req_id = req.get("id")
    params = req.get("params") or {}

    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "low-token-skills", "version": "2.0.0"},
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": _tools_schema()}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        try:
            raw = _dispatch_tool(name, args, repo_root)
            guarded = budget.record_and_guard(raw, tmp_dir=repo_root / ".tmp_outputs", guard=(name != "list_skills"))
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": guarded}],
                    "_budget": {"used_tokens": budget.used_tokens, "limit_tokens": budget.limit_tokens},
                },
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"isError": True, "content": [{"type": "text", "text": str(exc)}]},
            }
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def _run_py(script_path: pathlib.Path, cli_args: list[str], cwd: pathlib.Path) -> str:
    proc = subprocess.run([sys.executable, str(script_path), *cli_args], cwd=str(cwd), capture_output=True, text=True)
    return proc.stdout or proc.stderr


def _dispatch_tool(name: str, args: dict, repo_root: pathlib.Path) -> str:
    entries = {e.name: e for e in parse_index_yaml(repo_root / "skills" / "_index.yaml")}
    if name == "list_skills":
        return json.dumps([{"name": e.name, "triggers": e.triggers, "summary": e.summary} for e in entries.values()], separators=(",", ":"))
    if name == "load_skill":
        skill_name = args.get("name", "")
        if skill_name not in entries:
            raise ValueError(f"Unknown skill: {skill_name}")
        return (repo_root / entries[skill_name].path).read_text(encoding="utf-8")
    if name == "query_code_graph":
        script = repo_root / "skills/repo-map/scripts/code_graph.py"
        root = str(args.get("root") or repo_root)
        budget = str(args.get("budget_tokens") or 600)
        return _run_py(script, ["query", str(args["term"]), "--root", root, "--budget", budget], repo_root)
    if name == "reuse_check":
        script = repo_root / "skills/minimal-code/scripts/reuse_check.py"
        root = str(args.get("root") or repo_root)
        return _run_py(script, [str(args["task"]), "--root", root], repo_root)
    if name == "diff_gate":
        script = repo_root / "skills/minimal-code/scripts/diff_gate.py"
        cli = ["--staged"] if args.get("staged", True) else []
        return _run_py(script, cli, repo_root)
    if name == "run_skill_script":
        skill_name = args.get("skill", "")
        script_name = pathlib.Path(args.get("script", "")).name
        if skill_name not in entries:
            raise ValueError(f"Unknown skill: {skill_name}")
        script_path = (repo_root / entries[skill_name].path).parent / "scripts" / script_name
        if not script_path.exists():
            raise ValueError(f"Script not found: {script_path.name}")
        return _run_py(script_path, [str(a) for a in (args.get("args") or [])], repo_root)
    raise ValueError(f"Unknown tool: {name}")


def main() -> None:
    budget = SessionBudget()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        resp = handle_request(json.loads(line), budget=budget)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
