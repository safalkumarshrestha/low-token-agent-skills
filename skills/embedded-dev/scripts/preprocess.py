import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'embedded-dev'
SUMMARY = 'Develop firmware for microcontrollers with tight memory budgets.'
EXTENSIONS = ['.c', '.h', '.cpp', '.rs']
SIGNALS = ['volatile|ISR|DMA|malloc|interrupt|register|watchdog|stack', 'printf|float']
CHECKS = ['Avoid dynamic allocation (malloc) in real-time/ISR paths', 'Check volatile registers, stack depth, and race conditions']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
