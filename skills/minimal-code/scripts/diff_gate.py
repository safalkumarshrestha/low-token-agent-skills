import json
import re
import subprocess
import sys

SECURITY_PATTERNS = {
    "sql_interpolation": re.compile(r"^\+.*SELECT\s+.*(%s|\{|\+\s*\w)", re.IGNORECASE),
    "hardcoded_secret": re.compile(r"^\+.*(password|secret|api_key|token)\s*=\s*['\"][^'\"]+['\"]", re.IGNORECASE),
    "unsafe_exec": re.compile(r"^\+.*(\beval\(|\bexec\(|shell\s*=\s*True)"),
}
TEST_FILE_RE = re.compile(r"(^|/)tests?/|(_test|\.test|\.spec)\.", re.IGNORECASE)


def main() -> None:
    mode = "--staged" if "--staged" in sys.argv else "HEAD~1..HEAD"
    try:
        numstat = subprocess.check_output(["git", "diff", mode, "--numstat"], text=True).strip().splitlines()
        diff = subprocess.check_output(["git", "diff", mode, "-U0"], text=True)
    except subprocess.CalledProcessError as exc:
        print(json.dumps({"status": "ERROR", "message": f"git diff failed ({exc.returncode})"}))
        sys.exit(1)

    total_added = 0
    total_deleted = 0
    code_files = []
    test_files = []

    for line in numstat:
        parts = line.split("\t")
        if len(parts) != 3:
            continue
        add_s, del_s, path = parts
        added = int(add_s) if add_s.isdigit() else 0
        deleted = int(del_s) if del_s.isdigit() else 0
        total_added += added
        total_deleted += deleted
        if TEST_FILE_RE.search(path):
            test_files.append(path)
        elif pathlib_suffix(path) in {".py", ".js", ".ts", ".tsx", ".go", ".java", ".rs"}:
            code_files.append(path)

    security_flags = []
    for line in diff.splitlines():
        for name, rx in SECURITY_PATTERNS.items():
            if rx.search(line) and name not in security_flags:
                security_flags.append(name)

    bloat_flags = []
    if total_added > 180 and total_added > (total_deleted * 4 + 120):
        bloat_flags.append(f"Large net addition (+{total_added}/-{total_deleted}); verify no unnecessary abstractions.")

    missing_tests = bool(code_files) and not bool(test_files) and total_added >= 10

    if security_flags:
        status = "FAIL"
    elif missing_tests or bloat_flags:
        status = "WARN"
    else:
        status = "PASS"

    print(
        json.dumps(
            {
                "status": status,
                "added": total_added,
                "deleted": total_deleted,
                "code_files": code_files,
                "test_files": test_files,
                "missing_tests": missing_tests,
                "security_flags": security_flags,
                "bloat_flags": bloat_flags,
            },
            indent=2,
        )
    )


def pathlib_suffix(path: str) -> str:
    idx = path.rfind(".")
    return path[idx:].lower() if idx != -1 else ""


if __name__ == "__main__":
    main()
