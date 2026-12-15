import json
import subprocess
import sys

RISK_KEYWORDS = ("SELECT ", "password", "secret", "token", "eval(", "exec(", "chmod", "auth", "subprocess")


def main() -> None:
    mode = "--staged" if "--staged" in sys.argv else "HEAD~1..HEAD"
    try:
        stat = subprocess.check_output(["git", "diff", mode, "--numstat"], text=True).strip().splitlines()
        diff = subprocess.check_output(["git", "diff", mode, "-U1"], text=True)
    except subprocess.CalledProcessError as exc:
        print(json.dumps({"error": f"git diff failed ({exc.returncode})"}))
        sys.exit(1)

    files = []
    for line in stat:
        parts = line.split("\t")
        if len(parts) == 3:
            added, deleted, path = parts
            files.append({"file": path, "added": added, "deleted": deleted})

    diff_lower = diff.lower()
    risk_hits = [kw for kw in RISK_KEYWORDS if kw.lower() in diff_lower]
    print(json.dumps({"mode": mode, "files": files, "risk_signals": risk_hits}, indent=2))


if __name__ == "__main__":
    main()
