import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'adr-author'
SUMMARY = 'Draft concise Architecture Decision Records.'
EXTENSIONS = ['.md']
SIGNALS = ['status|context|decision|consequences|alternatives|trade-off', 'proposed|accepted']
CHECKS = ['Capture context, rejected alternatives, and trade-offs', 'Keep decision status and date explicit']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
