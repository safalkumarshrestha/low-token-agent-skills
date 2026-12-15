import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'growth-analyst'
SUMMARY = 'Analyze funnels, retention cohorts, and activation.'
EXTENSIONS = ['.sql', '.py', '.csv', '.md']
SIGNALS = ['funnel|cohort|retention|activation|churn|ltv|cac|conversion', 'NULL']
CHECKS = ['Verify event deduplication & cohort window definitions', 'Identify biggest funnel drop-off step']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
