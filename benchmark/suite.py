import json
import pathlib
import sys
import tempfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "skills/repo-map/scripts"))

from benchmark.compare import RunMetrics, print_comparison
from code_graph import build_or_update_graph, query_graph
from runtime.providers import estimate_tokens


def run_head_to_head() -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        proj = pathlib.Path(tmp)
        # Create a realistic 25-file codebase
        for i in range(25):
            mod = proj / f"service_{i}.py"
            body = [f"def helper_{i}_{j}(x, y):\n    '''Docstring {i}-{j} explaining business logic.'''\n    return x + y + {j}\n" for j in range(12)]
            if i == 0:
                body.append("def verify_jwt_token(token, secret):\n    return helper_0_1(len(token), len(secret))\n")
            if i == 1:
                body.append("def auth_middleware(req):\n    return verify_jwt_token(req.token, 'env')\n")
            mod.write_text("\n".join(body), encoding="utf-8")

        raw_code = "\n".join(p.read_text(encoding="utf-8") for p in sorted(proj.glob("*.py")))
        full_graph, _ = build_or_update_graph(proj)
        full_graph_text = json.dumps(full_graph)
        budgeted = query_graph(proj, "verify_jwt_token", budget_tokens=400)
        budgeted_text = json.dumps(budgeted)

        m_raw = RunMetrics("raw-file-reads", estimate_tokens(raw_code), 0, 250, turns=6)
        m_full_graph = RunMetrics("unbudgeted-graph", estimate_tokens(full_graph_text), 0, 250, turns=2)
        m_v2 = RunMetrics("v2-budgeted-graph", estimate_tokens(budgeted_text), 0, 250, turns=1)

        print("=== Head-to-Head Codebase Navigation Benchmark (25-file repo) ===")
        vs_raw = print_comparison(m_raw, m_v2)
        print()
        vs_graph = print_comparison(m_full_graph, m_v2)
        return {
            "raw_tokens": m_raw.billable_input,
            "unbudgeted_graph_tokens": m_full_graph.billable_input,
            "v2_budgeted_tokens": m_v2.billable_input,
            "saved_vs_raw_pct": round(vs_raw, 1),
            "saved_vs_unbudgeted_graph_pct": round(vs_graph, 1),
        }


if __name__ == "__main__":
    run_head_to_head()
