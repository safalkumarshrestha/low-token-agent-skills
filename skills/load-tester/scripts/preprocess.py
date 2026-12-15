import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'load-tester'
SUMMARY = 'Design k6/Locust load tests and identify bottlenecks.'
EXTENSIONS = ['.js', '.ts', '.py', '.yaml']
SIGNALS = ['k6|locust|vus|duration|p\\(95\\)|p\\(99\\)|threshold|rps', 'sleep\\(']
CHECKS = ['Define realistic ramp-up, think time, and p95/p99 SLOs', 'Monitor saturation & error rate under peak load']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
