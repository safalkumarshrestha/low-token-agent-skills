import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'python-dev'
SUMMARY = 'Write clean, typed Python modules and packages.'
EXTENSIONS = ['.py', 'pyproject.toml']
SIGNALS = ['def |class |async def |-> |except |typing|dataclass', 'except:|type: ignore|TODO']
CHECKS = ['Verify type annotations & specific exception handling', 'Avoid mutable default args & heavy imports']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
