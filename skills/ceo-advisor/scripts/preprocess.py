import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'ceo-advisor'
SUMMARY = 'Frame company strategy, board updates, and high-leverage executive decisions.'
EXTENSIONS = ['.md', '.txt']
SIGNALS = ['strategy|moat|runway|board|okr|priority|risk|trade-off', 'TODO']
CHECKS = ['Focus on top 3 strategic levers & irreversible decisions', 'Ground narrative in metrics, risks, and clear asks']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
