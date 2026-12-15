import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'feature-eng'
SUMMARY = 'Engineer predictive features and prevent data leakage.'
EXTENSIONS = ['.py', '.sql']
SIGNALS = ['fit_transform|groupby|rolling|lag|encode|impute|scaler', 'leakage|target']
CHECKS = ['Fit encoders/scalers strictly on training folds', 'Verify timestamp alignment to prevent target leakage']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
