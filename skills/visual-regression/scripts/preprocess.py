import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'visual-regression'
SUMMARY = 'Set up Playwright/Storybook visual diffing for UI.'
EXTENSIONS = ['.ts', '.js', '.tsx']
SIGNALS = ['toHaveScreenshot|storybook|playwright|viewport|mask|threshold', 'waitForTimeout']
CHECKS = ['Mask dynamic timestamps/animations in snapshots', 'Test mobile & desktop breakpoints deterministically']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
