import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'motion-designer'
SUMMARY = 'Implement smooth, accessible CSS and JS UI animations.'
EXTENSIONS = ['.css', '.scss', '.tsx', '.ts']
SIGNALS = ['@keyframes|transition|animation|cubic-bezier|prefers-reduced-motion|transform', 'top:|left:|width:|height:']
CHECKS = ['Animate transform/opacity for 60fps compositing', 'Respect prefers-reduced-motion media query']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
