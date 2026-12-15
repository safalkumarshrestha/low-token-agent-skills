import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'cto-advisor'
SUMMARY = 'Align technical architecture, build-vs-buy, and engineering org strategy.'
EXTENSIONS = ['.md', '.yaml']
SIGNALS = ['build vs buy|architecture|tech debt|hiring|reliability|security|roadmap', 'TODO']
CHECKS = ['Weigh build-vs-buy TCO, team skill, and lock-in', 'Tie architectural bets to business milestones']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
