import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'backend-dev'
SUMMARY = 'Design and implement backend APIs, services, and data models with minimal token overhead.'
EXTENSIONS = ['.py', '.ts', '.go', '.java', '.cs', '.sql']
SIGNALS = ['router|endpoint|@app\\.|@Get|SELECT|INSERT|async def', 'TODO|FIXME|raise ']
CHECKS = ['Validate request/response schemas', 'Check error handling & DB transaction boundaries']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
