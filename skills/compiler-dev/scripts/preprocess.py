import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'compiler-dev'
SUMMARY = 'Build lexers, parsers, ASTs, and static analyzers.'
EXTENSIONS = ['.py', '.rs', '.cpp', '.ts']
SIGNALS = ['lexer|token|parser|ast|ir|typecheck|span|diagnostic|visit', 'recursion']
CHECKS = ['Attach source spans to every AST node & diagnostic', 'Guard against left-recursion and deep stack overflow']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
