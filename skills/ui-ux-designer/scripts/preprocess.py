import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'ui-ux-designer'
SUMMARY = 'Design accessible UI flows, design tokens, and component specs.'
EXTENSIONS = ['.tsx', '.css', '.scss', '.json', '.md']
SIGNALS = ['token|color|font|spacing|aria-|focus|contrast', 'px|rem']
CHECKS = ['Verify WCAG contrast & keyboard focus states', 'Keep spacing/color tokens consistent']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
