import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'sdk-designer'
SUMMARY = 'Design ergonomic, backwards-compatible client SDKs.'
EXTENSIONS = ['.py', '.ts', '.go', '.java']
SIGNALS = ['client|retry|timeout|paginate|exception|error|version|deprecated', 'breaking']
CHECKS = ['Ensure consistent pagination, retries, and typed errors', 'Preserve backwards compatibility on public surfaces']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
