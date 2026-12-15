import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'sales-exec'
SUMMARY = 'Structure enterprise discovery, proposals, and deal closing.'
EXTENSIONS = ['.md', '.txt']
SIGNALS = ['meddic|pain|champion|budget|timeline|objection|roi|proposal', 'TODO']
CHECKS = ['Quantify customer pain & ROI before pricing discussion', 'Identify decision-maker, procurement steps, and timeline']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
