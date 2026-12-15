import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'a11y-auditor'
SUMMARY = 'Audit WCAG 2.2 compliance, ARIA, and keyboard navigation.'
EXTENSIONS = ['.tsx', '.jsx', '.html', '.vue', '.css']
SIGNALS = ['aria-|role=|alt=|tabindex|label|focus|contrast|<button|<img', 'onClick.*<div|tabindex="[1-9]']
CHECKS = ['Ensure interactive elements use semantic buttons/links', 'Verify alt text, form labels, and keyboard navigation']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
