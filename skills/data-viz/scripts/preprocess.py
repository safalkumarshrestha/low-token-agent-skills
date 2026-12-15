import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'data-viz'
SUMMARY = 'Create clear charts and dashboards from structured data.'
EXTENSIONS = ['.py', '.ts', '.tsx', '.json']
SIGNALS = ['chart|plot|axis|legend|tooltip|vega|echarts|plotly|matplotlib', 'pie|3d']
CHECKS = ['Ensure clear axis labels, units, and colorblind-safe palette', 'Avoid cluttered charts or truncated baselines']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
