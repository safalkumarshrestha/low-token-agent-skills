import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'i18n-specialist'
SUMMARY = 'Internationalize apps with locale formatting and translation keys.'
EXTENSIONS = ['.json', '.ts', '.tsx', '.po']
SIGNALS = ['i18n|t\\(|Intl\\.|locale|plural|rtl|dir=', 'hardcoded']
CHECKS = ['Extract hardcoded UI strings into locale keys', 'Use Intl.* for dates, numbers, and plurals']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
