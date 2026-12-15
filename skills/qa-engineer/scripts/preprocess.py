import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'qa-engineer'
SUMMARY = 'Design targeted test cases, reproduce bugs, and verify regressions.'
EXTENSIONS = ['.py', '.ts', '.js', '.feature']
SIGNALS = ['def test_|it\\(|describe\\(|assert|expect\\(', 'skip|xfail|sleep\\(']
CHECKS = ['Verify reproduction steps & assertions', 'Check boundary & negative test cases']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
