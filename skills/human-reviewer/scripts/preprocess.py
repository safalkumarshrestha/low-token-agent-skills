import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'human-reviewer'
SUMMARY = 'Perform human-in-the-loop quality, tone, accuracy, and edge-case review.'
EXTENSIONS = ['.md', '.txt', '.py', '.ts', '.json']
SIGNALS = ['TODO|TBD|FIXME|claim|assume|verify|edge case|tone|hallucinat', '\\?\\?\\?']
CHECKS = ['Verify every factual claim against source evidence', 'Check tone, edge cases, and requirement completeness']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
