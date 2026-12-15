import argparse
import json
import pathlib
import sys

REPO_MAP_SCRIPTS = pathlib.Path(__file__).resolve().parents[2] / "repo-map" / "scripts"
sys.path.insert(0, str(REPO_MAP_SCRIPTS))
from code_graph import query_graph


def main() -> None:
    parser = argparse.ArgumentParser(description="Pre-flight check: surface existing repo helpers to reuse before writing new code")
    parser.add_argument("task", help="Short task description or concept keywords")
    parser.add_argument("--root", default=".")
    parser.add_argument("--budget", type=int, default=450)
    args = parser.parse_args()

    res = query_graph(pathlib.Path(args.root).resolve(), args.task, budget_tokens=args.budget)
    output = {
        "reuse_candidates": [
            {"symbol": m["symbol"], "loc": m["loc"], "sig": m["sig"]}
            for m in res["matches"]
        ],
        "advice": "Reuse matching symbols above before creating new functions or dependencies."
        if res["matches"]
        else "No existing helpers matched; write minimal stdlib-first code.",
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
