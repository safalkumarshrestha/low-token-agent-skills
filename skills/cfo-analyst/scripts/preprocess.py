import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'cfo-analyst'
SUMMARY = 'Model runway, unit economics, burn rate, and financial forecasts.'
EXTENSIONS = ['.csv', '.xlsx', '.py', '.md']
SIGNALS = ['burn|runway|arr|mrr|gross margin|cac|ltv|cohort|ebitda', 'TODO']
CHECKS = ['Verify unit economics, gross margin, and cash runway', 'Stress-test base, upside, and downside scenarios']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
