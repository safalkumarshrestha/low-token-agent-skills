import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'onboarding-guide'
SUMMARY = 'Create 30-60-90 day engineering onboarding docs.'
EXTENSIONS = ['.md', '.txt']
SIGNALS = ['30|60|90|setup|env|architecture|runbook|buddy', 'TODO|TBD']
CHECKS = ['Include local setup verification & first-week tasks', 'Define clear 30/60/90-day milestones']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
