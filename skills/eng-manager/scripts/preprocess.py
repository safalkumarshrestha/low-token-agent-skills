import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'eng-manager'
SUMMARY = 'Plan team capacity, 1:1s, performance reviews, and delivery.'
EXTENSIONS = ['.md', '.txt']
SIGNALS = ['capacity|1:1|feedback|delivery|roadmap|hiring|burnout|on-call', 'TODO']
CHECKS = ['Balance delivery commitments with tech debt & on-call load', 'Keep feedback specific, observable, and actionable']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
