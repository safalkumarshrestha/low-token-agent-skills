import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'mlops-engineer'
SUMMARY = 'Automate model registries, serving, and drift monitoring.'
EXTENSIONS = ['.py', '.yaml', '.dockerfile']
SIGNALS = ['mlflow|bentoml|triton|registry|drift|shadow|canary|latency', 'latest']
CHECKS = ['Version models with data/code hash & schema signature', 'Configure drift alerts & canary rollback']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
