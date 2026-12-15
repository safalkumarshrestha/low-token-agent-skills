import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'fuzz-tester'
SUMMARY = 'Write property-based and fuzz tests for parsers and APIs.'
EXTENSIONS = ['.py', '.go', '.rs', '.ts']
SIGNALS = ['hypothesis|atheris|fuzz|Fuzz|arbitrary|invariant|crash', 'panic|assert']
CHECKS = ['Target parsers, decoders, and state transitions', 'Minimize failing corpus inputs into regression tests']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
