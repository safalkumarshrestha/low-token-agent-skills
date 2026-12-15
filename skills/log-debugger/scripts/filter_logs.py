import json
import re
import sys
from collections import Counter

ERR_RE = re.compile(r"(ERROR|FATAL|CRITICAL|Exception|Traceback)", re.IGNORECASE)
NORM_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}[^\s]*|\b0x[0-9a-fA-F]+\b|\b\d+\b")


def main() -> None:
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python3 filter_logs.py <log_file> [--top N]"}))
        sys.exit(1)

    path = sys.argv[1]
    top_n = 15
    if "--top" in sys.argv:
        idx = sys.argv.index("--top")
        if idx + 1 < len(sys.argv):
            top_n = int(sys.argv[idx + 1])

    counts = Counter()
    samples = {}
    total_lines = 0
    error_lines = 0

    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            total_lines += 1
            if ERR_RE.search(line):
                error_lines += 1
                sig = NORM_RE.sub("<N>", line.strip())[:160]
                counts[sig] += 1
                samples.setdefault(sig, line.strip()[:220])

    top_errors = [
        {"count": c, "signature": sig, "sample": samples[sig]}
        for sig, c in counts.most_common(top_n)
    ]
    print(json.dumps({"total_lines": total_lines, "error_lines": error_lines, "top_errors": top_errors}, indent=2))


if __name__ == "__main__":
    main()
