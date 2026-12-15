import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'localization-qa'
SUMMARY = 'Verify translated UIs for truncation, encoding, and plurals.'
EXTENSIONS = ['.json', '.po', '.tsx', '.html']
SIGNALS = ['overflow|ellipsis|rtl|utf-8|plural|date|currency|placeholder', '\\{0\\}|%s']
CHECKS = ['Check UI truncation/overflow for longer locales (DE/FI)', 'Verify ICU plurals, RTL mirroring, and variable placeholders']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
