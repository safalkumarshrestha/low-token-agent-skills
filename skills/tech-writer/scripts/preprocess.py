import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'tech-writer'
SUMMARY = 'Write concise READMEs, API docs, and changelogs grounded in verified code.'
EXTENSIONS = ['.md', '.mdx', '.rst', '.yaml', '.json']
SIGNALS = ['^#+ |```|http|TODO|TBD', 'deprecated|breaking']
CHECKS = ['Verify code examples & CLI flags match source', 'Keep headings scannable and concise']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
