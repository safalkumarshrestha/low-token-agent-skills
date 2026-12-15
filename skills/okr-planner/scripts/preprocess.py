import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'okr-planner'
SUMMARY = 'Draft measurable quarterly OKRs and key results.'
EXTENSIONS = ['.md', '.txt']
SIGNALS = ['objective|key result|baseline|target|quarter|owner|confidence', 'output']
CHECKS = ['Ensure Key Results measure outcomes, not tasks', 'Include baseline, target, and measurement source']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
