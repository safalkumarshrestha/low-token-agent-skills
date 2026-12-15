import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'typescript-dev'
SUMMARY = 'Write strict TypeScript with clean types and zero any.'
EXTENSIONS = ['.ts', '.tsx', 'tsconfig.json']
SIGNALS = ['interface |type |export |async |unknown|never', ': any|as any|@ts-ignore']
CHECKS = ['Eliminate any / @ts-ignore usages', 'Enable strict null checks & explicit return types']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
