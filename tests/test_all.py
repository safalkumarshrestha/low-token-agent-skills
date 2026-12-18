import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

from benchmark.compare import RunMetrics, print_comparison
from runtime.compactor import compact_history
from runtime.providers import estimate_tokens
from runtime.router import match_skill, parse_index_yaml
from runtime.runner import run_task
from runtime.tool_guard import guard_output

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestLowTokenSkillsFramework(unittest.TestCase):
    def test_router_matches_correct_skill_and_respects_not_for(self):
        entries = parse_index_yaml(REPO_ROOT / "skills" / "_index.yaml")
        self.assertGreaterEqual(len(entries), 100)
        self.assertEqual(match_skill("Please review PR for auth changes", entries).name, "code-review")
        self.assertEqual(match_skill("Analyze CSV sales.csv for nulls", entries).name, "data-analysis")
        self.assertEqual(match_skill("Debug log crash spike in prod.log", entries).name, "log-debugger")
        self.assertIsNone(match_skill("Write a poem about clouds", entries))

    @unittest.skipIf(os.name == "nt", "bash/symlinks test requires POSIX environment")
    def test_setup_links_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_repo = pathlib.Path(tmp)
            (tmp_repo / "AGENTS.md").write_text("# test\n", encoding="utf-8")
            sh = tmp_repo / "setup_links.sh"
            sh.write_text((REPO_ROOT / "setup_links.sh").read_text(encoding="utf-8"), encoding="utf-8")
            subprocess.run(["bash", str(sh)], check=True, capture_output=True)
            self.assertTrue((tmp_repo / "CLAUDE.md").is_symlink())
            self.assertTrue((tmp_repo / "GEMINI.md").is_symlink())
            self.assertEqual((tmp_repo / "CLAUDE.md").resolve(), (tmp_repo / "AGENTS.md").resolve())

    def test_diff_summary_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_repo = pathlib.Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=str(tmp_repo), check=True)
            subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=str(tmp_repo), check=True)
            subprocess.run(["git", "config", "user.name", "T"], cwd=str(tmp_repo), check=True)
            (tmp_repo / "app.py").write_text("x = 1\n", encoding="utf-8")
            subprocess.run(["git", "add", "app.py"], cwd=str(tmp_repo), check=True)
            subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=str(tmp_repo), check=True)
            (tmp_repo / "app.py").write_text("x = 1\nq = 'SELECT * FROM users'\nsecret = '123'\n", encoding="utf-8")
            subprocess.run(["git", "add", "app.py"], cwd=str(tmp_repo), check=True)

            script = REPO_ROOT / "skills/code-review/scripts/diff_summary.py"
            res = subprocess.run([sys.executable, str(script), "--staged"], cwd=str(tmp_repo), capture_output=True, text=True, check=True)
            data = json.loads(res.stdout)
            self.assertEqual(data["files"][0]["file"], "app.py")
            self.assertIn("SELECT ", data["risk_signals"])
            self.assertIn("secret", data["risk_signals"])

    def test_profile_csv_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            csv_file = pathlib.Path(tmp) / "data.csv"
            csv_file.write_text("id,amount,status\n1,10.5,ok\n2,20.0,ok\n3,,fail\n4,30.5,ok\n", encoding="utf-8")
            script = REPO_ROOT / "skills/data-analysis/scripts/profile_csv.py"
            res = subprocess.run([sys.executable, str(script), str(csv_file)], capture_output=True, text=True, check=True)
            data = json.loads(res.stdout)
            self.assertEqual(data["row_count"], 4)
            self.assertEqual(data["columns"]["amount"]["median"], 20.0)
            self.assertEqual(data["columns"]["amount"]["nulls"], 1)

    def test_filter_logs_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            log_file = pathlib.Path(tmp) / "app.log"
            lines = ["2026-12-15T10:00:01 INFO ok"] * 200
            lines += [f"2026-12-15T10:00:{i:02d} ERROR DB timeout port {5400+i}" for i in range(15)]
            lines += ["2026-12-15T10:02:00 CRITICAL OOM killer triggered"] * 2
            log_file.write_text("\n".join(lines), encoding="utf-8")
            script = REPO_ROOT / "skills/log-debugger/scripts/filter_logs.py"
            res = subprocess.run([sys.executable, str(script), str(log_file), "--top", "5"], capture_output=True, text=True, check=True)
            data = json.loads(res.stdout)
            self.assertEqual(data["total_lines"], 217)
            self.assertEqual(data["error_lines"], 17)
            self.assertEqual(data["top_errors"][0]["count"], 15)

    def test_tool_guard_truncation_and_spill(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = pathlib.Path(tmp)
            self.assertEqual(guard_output("short", tmp_dir=tmp_dir), "short")
            huge = "\n".join(f"log line {i}" for i in range(300))
            out = guard_output(huge, max_lines=100, max_chars=4000, tmp_dir=tmp_dir)
            self.assertIn("TRUNCATED: 300 lines", out)
            self.assertTrue(any(tmp_dir.glob("out_*.txt")))

    def test_compactor_collapses_old_tool_outputs(self):
        msgs = [
            {"role": "user", "content": "u1"},
            {"role": "tool", "content": "X" * 1000},
            {"role": "assistant", "content": "a1"},
            {"role": "user", "content": "u2"},
            {"role": "tool", "content": "recent"},
            {"role": "assistant", "content": "a2"},
        ]
        comp = compact_history(msgs, keep_recent_turns=2)
        self.assertIn("[Compacted tool output (1000 chars):", comp[1]["content"])
        self.assertEqual(comp[4]["content"], "recent")

    def test_end_to_end_runner_beats_raw_baseline_tokens(self):
        with tempfile.TemporaryDirectory() as tmp:
            log_file = pathlib.Path(tmp) / "huge.log"
            lines = ["2026-12-15T10:00:01 INFO request completed latency=12ms user=abc"] * 800
            lines += [f"2026-12-15T10:01:{i:02d} ERROR Redis connection refused port {6379+i}" for i in range(25)]
            raw_text = "\n".join(lines)
            log_file.write_text(raw_text, encoding="utf-8")

            # Simulated baseline: dumping full log into prompt
            baseline_metrics = RunMetrics("raw-baseline", input_tokens=estimate_tokens(raw_text), cached_tokens=0, output_tokens=120, turns=1)

            # 3-tier skill runner: routes to log-debugger, runs filter_logs.py, guards output
            reply, skill_metrics = run_task(REPO_ROOT, "debug log huge.log", provider="mock", script_args=[str(log_file), "--top", "5"])
            self.assertIn("Structured Summary", reply)
            saved_pct = print_comparison(baseline_metrics, skill_metrics)
            self.assertGreater(saved_pct, 75.0)

    def test_mcp_server_stdio_protocol(self):
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "list_skills", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "load_skill", "arguments": {"name": "code-review"}}},
        ]
        stdin_payload = "\n".join(json.dumps(r) for r in requests) + "\n"
        res = subprocess.run(
            [sys.executable, "-m", "runtime.mcp_server"],
            cwd=str(REPO_ROOT),
            input=stdin_payload,
            capture_output=True,
            text=True,
            check=True,
        )
        responses = [json.loads(line) for line in res.stdout.strip().splitlines()]
        self.assertEqual(len(responses), 4)
        self.assertEqual(responses[0]["result"]["serverInfo"]["name"], "low-token-skills")
        tool_names = [t["name"] for t in responses[1]["result"]["tools"]]
        self.assertTrue({"list_skills", "load_skill", "run_skill_script", "query_code_graph", "reuse_check", "diff_gate"}.issubset(set(tool_names)))
        skills_list = json.loads(responses[2]["result"]["content"][0]["text"])
        self.assertGreaterEqual(len(skills_list), 100)
        self.assertIn("name: code-review", responses[3]["result"]["content"][0]["text"])

    def test_new_skill_scaffolder(self):
        from tools.new_skill import scaffold_skill

        with tempfile.TemporaryDirectory() as tmp:
            tmp_repo = pathlib.Path(tmp)
            (tmp_repo / "skills").mkdir()
            (tmp_repo / "skills" / "_index.yaml").write_text("skills:\n", encoding="utf-8")
            created = scaffold_skill(
                tmp_repo,
                name="api-audit",
                summary="Check OpenAPI specs for breaking changes.",
                triggers=["audit api", "check openapi"],
                not_for=["log debugging"],
            )
            self.assertTrue((created / "SKILL.md").exists())
            self.assertTrue((created / "scripts" / "preprocess.py").exists())
            entries = parse_index_yaml(tmp_repo / "skills" / "_index.yaml")
            self.assertEqual(len(entries), 1)
            self.assertEqual(match_skill("Please audit api spec", entries).name, "api-audit")

    def test_code_graph_incremental_and_strict_budget(self):
        sys.path.insert(0, str(REPO_ROOT / "skills/repo-map/scripts"))
        from code_graph import build_or_update_graph, query_graph

        with tempfile.TemporaryDirectory() as tmp:
            proj = pathlib.Path(tmp)
            (proj / "auth.py").write_text(
                "def verify_jwt(token):\n    return parse_claims(token)\n\ndef parse_claims(t):\n    return {}\n",
                encoding="utf-8",
            )
            (proj / "api.py").write_text(
                "from auth import verify_jwt\ndef handle_login(req):\n    return verify_jwt(req)\n",
                encoding="utf-8",
            )
            (proj / "ui.ts").write_text("export function renderDatePicker(value: string) { return value; }\n", encoding="utf-8")

            _, stats1 = build_or_update_graph(proj)
            self.assertEqual(stats1["indexed"], 3)
            _, stats2 = build_or_update_graph(proj)
            self.assertEqual(stats2["indexed"], 0)
            self.assertEqual(stats2["cached"], 3)

            res = query_graph(proj, "verify_jwt", budget_tokens=300)
            self.assertLessEqual(res["estimated_tokens"], 300)
            self.assertEqual(res["matches"][0]["symbol"], "verify_jwt")
            self.assertIn("handle_login", res["matches"][0]["callers"])
            self.assertIn("parse_claims", res["matches"][0]["callees"])

    def test_reuse_check_surfaces_existing_helpers(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = pathlib.Path(tmp)
            (proj / "dates.py").write_text("def format_iso_date(dt):\n    return str(dt)\n", encoding="utf-8")
            script = REPO_ROOT / "skills/minimal-code/scripts/reuse_check.py"
            res = subprocess.run([sys.executable, str(script), "format date", "--root", str(proj)], capture_output=True, text=True, check=True)
            data = json.loads(res.stdout)
            self.assertEqual(data["reuse_candidates"][0]["symbol"], "format_iso_date")

    def test_diff_gate_flags_security_and_missing_tests(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = pathlib.Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=str(proj), check=True)
            subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=str(proj), check=True)
            subprocess.run(["git", "config", "user.name", "T"], cwd=str(proj), check=True)
            (proj / "core.py").write_text("x = 1\n", encoding="utf-8")
            subprocess.run(["git", "add", "core.py"], cwd=str(proj), check=True)
            subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=str(proj), check=True)

            # Stage risky code without tests -> FAIL
            (proj / "core.py").write_text(
                "x = 1\n" + "\n".join(f"v{i} = {i}" for i in range(12)) + "\nsecret = 'hardcoded'\n",
                encoding="utf-8",
            )
            subprocess.run(["git", "add", "core.py"], cwd=str(proj), check=True)
            script = REPO_ROOT / "skills/minimal-code/scripts/diff_gate.py"
            res = subprocess.run([sys.executable, str(script), "--staged"], cwd=str(proj), capture_output=True, text=True, check=True)
            verdict = json.loads(res.stdout)
            self.assertEqual(verdict["status"], "FAIL")
            self.assertTrue(verdict["missing_tests"])
            self.assertIn("hardcoded_secret", verdict["security_flags"])

    def test_mcp_v2_budget_and_graph_tools(self):
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "query_code_graph", "arguments": {"term": "guard_output", "budget_tokens": 400}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "reuse_check", "arguments": {"task": "compact history"}}},
        ]
        stdin_payload = "\n".join(json.dumps(r) for r in requests) + "\n"
        res = subprocess.run(
            [sys.executable, "-m", "runtime.mcp_server"],
            cwd=str(REPO_ROOT),
            input=stdin_payload,
            capture_output=True,
            text=True,
            check=True,
        )
        responses = [json.loads(line) for line in res.stdout.strip().splitlines()]
        self.assertEqual(responses[0]["result"]["serverInfo"]["version"], "2.0.0")
        tool_names = [t["name"] for t in responses[1]["result"]["tools"]]
        self.assertIn("query_code_graph", tool_names)
        self.assertIn("reuse_check", tool_names)
        self.assertIn("diff_gate", tool_names)
        self.assertIn("guard_output", responses[2]["result"]["content"][0]["text"])
        self.assertGreater(responses[2]["result"]["_budget"]["used_tokens"], 0)
        self.assertIn("compact_history", responses[3]["result"]["content"][0]["text"])

    def test_head_to_head_benchmark_suite(self):
        from benchmark.suite import run_head_to_head

        results = run_head_to_head()
        self.assertGreater(results["saved_vs_raw_pct"], 90.0)
        self.assertGreater(results["saved_vs_unbudgeted_graph_pct"], 85.0)

    def test_domain_preprocess_scripts_work_on_file_and_query(self):
        with tempfile.TemporaryDirectory() as tmp:
            tf = pathlib.Path(tmp) / "main.tf"
            tf.write_text('resource "aws_s3_bucket" "b" {}\ncidr_blocks = ["0.0.0.0/0"]\n', encoding="utf-8")
            script = REPO_ROOT / "skills/terraform-iac/scripts/preprocess.py"
            res = subprocess.run([sys.executable, str(script), str(tf)], capture_output=True, text=True, check=True)
            data = json.loads(res.stdout)
            self.assertEqual(data["skill"], "terraform-iac")
            self.assertEqual(data["mode"], "file")
            self.assertGreaterEqual(len(data["signal_hits"]), 2)

            q_script = REPO_ROOT / "skills/system-design-engineer/scripts/preprocess.py"
            q_res = subprocess.run([sys.executable, str(q_script), "URL shortener 10k QPS"], capture_output=True, text=True, check=True)
            q_data = json.loads(q_res.stdout)
            self.assertEqual(q_data["mode"], "query")
            self.assertEqual(q_data["skill"], "system-design-engineer")
            self.assertTrue(len(q_data["checks"]) >= 2)


    def test_all_skills_frontmatter_and_agensi_packaging(self):
        import zipfile
        from tools.package_agensi import build_packs, validate_skill_md

        skill_dirs = sorted(p for p in (REPO_ROOT / "skills").iterdir() if p.is_dir())
        self.assertEqual(len(skill_dirs), 122)
        for sdir in skill_dirs:
            name, desc = validate_skill_md(sdir)
            self.assertEqual(name, sdir.name)
            self.assertGreater(len(desc), 20)

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = pathlib.Path(tmp)
            summaries = build_packs(out_dir=out_dir)
            self.assertEqual(len(summaries), 8)
            self.assertEqual(sum(s["skills"] for s in summaries), 122)
            for s in summaries:
                self.assertLessEqual(s["files"], 100)
                self.assertLessEqual(s["bytes"], 5 * 1024 * 1024)
                with zipfile.ZipFile(out_dir / s["zip"], "r") as zf:
                    names = zf.namelist()
                    self.assertFalse(any("__pycache__" in n or n.endswith(".pyc") for n in names))

    def test_high_demand_skills_scripts_and_routing(self):
        entries = parse_index_yaml(REPO_ROOT / "skills" / "_index.yaml")
        self.assertEqual(match_skill("Write a conventional commit message for staged diff", entries).name, "git-automation")
        self.assertEqual(match_skill("Generate pytest unit tests for auth module", entries).name, "test-generator")
        self.assertEqual(match_skill("Validate openclaw skill bundle", entries).name, "openclaw-skill-dev")
        self.assertEqual(match_skill("Deduplicate cold email prospect list", entries).name, "lead-gen-outreach")
        self.assertEqual(match_skill("Run SEO audit and llms.txt GEO check", entries).name, "growth-seo-audit")
        self.assertEqual(match_skill("Tell a Nepali folklore story with an emotional hook", entries).name, "grandfather-storytelling")

        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = pathlib.Path(tmp)
            # 1. git_prep.py
            git_repo = tmp_dir / "repo"
            git_repo.mkdir()
            subprocess.run(["git", "init", "-q"], cwd=str(git_repo), check=True)
            subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=str(git_repo), check=True)
            subprocess.run(["git", "config", "user.name", "T"], cwd=str(git_repo), check=True)
            (git_repo / "app.py").write_text("x = 1\n", encoding="utf-8")
            subprocess.run(["git", "add", "app.py"], cwd=str(git_repo), check=True)
            subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=str(git_repo), check=True)
            (git_repo / "app.py").write_text("def greet():\n    return 'hi'\n", encoding="utf-8")
            subprocess.run(["git", "add", "app.py"], cwd=str(git_repo), check=True)
            g_res = subprocess.run(
                [sys.executable, str(REPO_ROOT / "skills/git-automation/scripts/git_prep.py"), "--root", str(git_repo), "--staged"],
                capture_output=True, text=True, check=True,
            )
            self.assertEqual(json.loads(g_res.stdout)["suggested_type"], "feat")

            # 2. detect_tests.py
            (git_repo / "pyproject.toml").write_text("[tool.pytest.ini_options]\n", encoding="utf-8")
            (git_repo / "test_app.py").write_text("def test_greet(): pass\n", encoding="utf-8")
            t_res = subprocess.run(
                [sys.executable, str(REPO_ROOT / "skills/test-generator/scripts/detect_tests.py"), str(git_repo)],
                capture_output=True, text=True, check=True,
            )
            t_data = json.loads(t_res.stdout)
            self.assertEqual(t_data["framework"], "pytest")
            self.assertEqual(t_data["target_symbols"][0]["symbol"], "greet")

            # 3. validate_openclaw.py
            oc_skill = tmp_dir / "my-skill"
            oc_skill.mkdir()
            (oc_skill / "SKILL.md").write_text("---\nname: my-skill\ndescription: Short valid skill.\n---\n# Hi\n", encoding="utf-8")
            o_res = subprocess.run(
                [sys.executable, str(REPO_ROOT / "skills/openclaw-skill-dev/scripts/validate_openclaw.py"), str(oc_skill)],
                capture_output=True, text=True, check=True,
            )
            self.assertEqual(json.loads(o_res.stdout)["valid_count"], 1)

            # 4. prep_leads.py
            leads_csv = tmp_dir / "leads.csv"
            leads_csv.write_text(
                "email,company,role\nalice@acme.com,Acme,CTO\nalice@acme.com,Acme,CTO\ninfo@beta.io,Beta,Ops\nbad-email,X,Y\n",
                encoding="utf-8",
            )
            l_res = subprocess.run(
                [sys.executable, str(REPO_ROOT / "skills/lead-gen-outreach/scripts/prep_leads.py"), str(leads_csv)],
                capture_output=True, text=True, check=True,
            )
            l_data = json.loads(l_res.stdout)
            self.assertEqual(l_data["unique_valid_leads"], 2)
            self.assertEqual(l_data["duplicate_emails"], 1)
            self.assertEqual(l_data["generic_role_emails"], 1)

            # 5. audit_seo_geo.py
            site = tmp_dir / "site"
            site.mkdir()
            (site / "index.html").write_text("<html><head><title>Home</title></head><body><h1>Hi</h1></body></html>", encoding="utf-8")
            (site / "llms.txt").write_text("# Site\n", encoding="utf-8")
            s_res = subprocess.run(
                [sys.executable, str(REPO_ROOT / "skills/growth-seo-audit/scripts/audit_seo_geo.py"), str(site)],
                capture_output=True, text=True, check=True,
            )
            s_data = json.loads(s_res.stdout)
            self.assertTrue(s_data["geo_readiness"]["has_llms_txt"])
            self.assertIn("meta_description", s_data["pages_with_gaps"][0]["missing"])

            # 6. story_audit.py
            bad_draft = "Once upon a time, he was very lonely and tears streamed down his face. That is why kindness wins."
            bad_res = subprocess.run(
                [sys.executable, str(REPO_ROOT / "skills/grandfather-storytelling/scripts/story_audit.py"), "--text", bad_draft],
                capture_output=True, text=True, check=True,
            )
            bad_data = json.loads(bad_res.stdout)
            self.assertFalse(bad_data["pass"])
            self.assertTrue(bad_data["hook_check"]["throat_clearing"])
            self.assertTrue(bad_data["ending_check"]["abstract_or_moral_flag"])

            good_draft = (
                "The poorest tailor in Patan refused to charge the mayor a single rupee. "
                "Every winter for six years the mayor tossed a torn wool coat onto the counter, never looking up. "
                "On the seventh winter, the tailor lifted the lining and laid six unspent banknotes on the wood. "
                "I stitch cloth, sir. Not debts."
            )
            good_res = subprocess.run(
                [sys.executable, str(REPO_ROOT / "skills/grandfather-storytelling/scripts/story_audit.py"), "--text", good_draft],
                capture_output=True, text=True, check=True,
            )
            self.assertTrue(json.loads(good_res.stdout)["pass"])


if __name__ == "__main__":
    unittest.main()
