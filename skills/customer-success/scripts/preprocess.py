import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'customer-success'
SUMMARY = 'Drive customer onboarding, QBRs, renewals, and churn prevention.'
EXTENSIONS = ['.md', '.csv']
SIGNALS = ['onboarding|qbr|health score|adoption|renewal|churn|expansion|nps', 'risk']
CHECKS = ['Track time-to-first-value & adoption leading indicators', 'Flag renewal risks early with executive sponsor plan']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
