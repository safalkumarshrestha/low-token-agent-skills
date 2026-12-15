import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'tailwind-stylist'
SUMMARY = 'Style responsive UIs cleanly with Tailwind CSS utilities.'
EXTENSIONS = ['.tsx', '.jsx', '.html', '.vue', '.css']
SIGNALS = ['className=|class=|@apply|tailwind|sm:|md:|lg:|dark:', '!important']
CHECKS = ['Use consistent spacing/color tokens & responsive prefixes', 'Avoid arbitrary magic values where theme tokens exist']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
