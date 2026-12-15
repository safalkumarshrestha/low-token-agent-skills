import argparse
import pathlib
import subprocess
import sys

from benchmark.compare import RunMetrics
from runtime.compactor import compact_history
from runtime.providers import call_provider
from runtime.router import match_skill, parse_index_yaml
from runtime.tool_guard import guard_output


def run_task(
    repo_root: pathlib.Path,
    task: str,
    provider: str = "mock",
    script_args: list[str] | None = None,
    model: str | None = None,
) -> tuple[str, RunMetrics]:
    agents_md = (repo_root / "AGENTS.md").read_text(encoding="utf-8")
    index_path = repo_root / "skills" / "_index.yaml"
    entries = parse_index_yaml(index_path)

    system_prompt = agents_md + "\n\n" + index_path.read_text(encoding="utf-8")
    matched = match_skill(task, entries)
    messages: list[dict] = [{"role": "user", "content": task}]

    if matched:
        skill_md = (repo_root / matched.path).read_text(encoding="utf-8")
        messages.append({"role": "tool", "content": f"[Loaded {matched.path}]\n{skill_md}"})

        # Run matching Tier-3 script if arguments/target were provided
        scripts_dir = (repo_root / matched.path).parent / "scripts"
        scripts = sorted(scripts_dir.glob("*.py")) if scripts_dir.exists() else []
        if scripts and script_args is not None:
            cmd = [sys.executable, str(scripts[0]), *script_args]
            proc = subprocess.run(cmd, cwd=str(repo_root), capture_output=True, text=True)
            guarded = guard_output(proc.stdout or proc.stderr, tmp_dir=repo_root / ".tmp_outputs")
            messages.append({"role": "tool", "content": guarded})

    compacted = compact_history(messages, keep_recent_turns=4)
    resp = call_provider(provider, system_prompt, compacted, model=model)
    metrics = RunMetrics(
        label=f"{provider}:{matched.name if matched else 'no-skill'}",
        input_tokens=resp.input_tokens,
        cached_tokens=resp.cached_tokens,
        output_tokens=resp.output_tokens,
        turns=1,
    )
    return resp.text, metrics


def main() -> None:
    parser = argparse.ArgumentParser(description="Low-token 3-tier skill runner")
    parser.add_argument("--provider", default="mock", choices=["mock", "claude", "gemini", "openai"])
    parser.add_argument("--model", default=None)
    parser.add_argument("--task", required=True)
    parser.add_argument("--script-arg", action="append", default=None)
    args = parser.parse_args()

    repo_root = pathlib.Path(__file__).resolve().parent.parent
    text, metrics = run_task(repo_root, args.task, provider=args.provider, script_args=args.script_arg, model=args.model)
    print(text)
    print(f"\n[Metrics] label={metrics.label} billable_in={metrics.billable_input} out={metrics.output_tokens} ratio={metrics.output_to_input_ratio}")


if __name__ == "__main__":
    main()
