import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'people-ops'
SUMMARY = 'Design compensation bands, policies, and employee engagement.'
EXTENSIONS = ['.md', '.csv']
SIGNALS = ['band|level|equity|policy|engagement|retention|review|onboarding', 'TODO']
CHECKS = ['Ensure compensation bands & promotion criteria are consistent', 'Check policy clarity and compliance alignment']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
