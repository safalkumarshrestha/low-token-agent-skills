import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'agile-coach'
SUMMARY = 'Facilitate sprint planning, retros, and velocity tracking.'
EXTENSIONS = ['.md', '.csv']
SIGNALS = ['sprint|retro|velocity|wip|blocker|capacity|carryover', 'action']
CHECKS = ['Spot bottlenecks, WIP overload, and recurring blockers', 'Keep retro actions concrete and owned']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
