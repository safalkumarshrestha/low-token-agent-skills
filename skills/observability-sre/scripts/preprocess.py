import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'observability-sre'
SUMMARY = 'Set up metrics, traces, alerts, and SLOs.'
EXTENSIONS = ['.yml', '.yaml', '.json', '.py', '.go']
SIGNALS = ['metric|prometheus|otel|trace|span|alert|slo|histogram', 'severity:|for:']
CHECKS = ['Verify golden signals (latency, traffic, errors, saturation)', 'Avoid high-cardinality metric labels']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
