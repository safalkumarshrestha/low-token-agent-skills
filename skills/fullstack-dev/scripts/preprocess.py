import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'fullstack-dev'
SUMMARY = 'Coordinate end-to-end features across frontend, backend API, and tests.'
EXTENSIONS = ['.ts', '.tsx', '.py', '.sql', '.json']
SIGNALS = ['fetch\\(|axios|endpoint|router|schema|test\\(', 'TODO|FIXME']
CHECKS = ['Align frontend/backend API contracts', 'Verify end-to-end test coverage']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
