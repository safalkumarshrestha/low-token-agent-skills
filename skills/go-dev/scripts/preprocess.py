import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'go-dev'
SUMMARY = 'Build concurrent, idiomatic Go services and CLIs.'
EXTENSIONS = ['.go', 'go.mod']
SIGNALS = ['go func|context\\.Context|chan |select \\{|err != nil|defer ', 'panic\\(|TODO']
CHECKS = ['Propagate context.Context & check every err', 'Ensure goroutines exit cleanly without leaks']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
