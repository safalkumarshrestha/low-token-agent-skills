import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'product-manager'
SUMMARY = 'Write concise PRDs, user stories, and acceptance criteria.'
EXTENSIONS = ['.md', '.txt', '.yaml']
SIGNALS = ['goal|metric|user story|acceptance|scope|risk', 'TBD|TODO']
CHECKS = ['Clarify problem statement & success metrics', 'Define explicit acceptance criteria & non-goals']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
