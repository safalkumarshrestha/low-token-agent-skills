import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'graphics-designer'
SUMMARY = 'Create visual concepts, brand assets, typography, color systems, and layouts.'
EXTENSIONS = ['.svg', '.css', '.scss', '.json', '.md']
SIGNALS = ['color|hex|#[0-9a-f]{3,6}|font|typography|grid|margin|bleed|svg', 'TODO']
CHECKS = ['Verify color contrast, typography hierarchy, and grid alignment', 'Specify export formats, DPI/dimensions, and color profiles']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
