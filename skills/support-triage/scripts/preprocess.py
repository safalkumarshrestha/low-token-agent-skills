import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'support-triage'
SUMMARY = 'Triage customer bug reports into reproducible tickets.'
EXTENSIONS = ['.md', '.log', '.txt', '.json']
SIGNALS = ['repro|expected|actual|severity|environment|version|workaround', 'ERROR|Exception']
CHECKS = ['Extract minimal reproduction steps & environment details', 'Classify severity and check for known workarounds']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
