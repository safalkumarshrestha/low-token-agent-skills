import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'ml-engineer'
SUMMARY = 'Train, evaluate, and debug ML models and data pipelines with minimal token overhead.'
EXTENSIONS = ['.py', '.ipynb', '.yaml']
SIGNALS = ['fit\\(|predict\\(|torch|sklearn|loss|epoch|train_test_split', 'random_state|seed']
CHECKS = ['Check train/val/test split leakage', 'Verify metric tracking & reproducibility seeds']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
