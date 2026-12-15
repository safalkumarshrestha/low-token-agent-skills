import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'dbt-engineer'
SUMMARY = 'Build tested, modular dbt SQL models and macros.'
EXTENSIONS = ['.sql', '.yml']
SIGNALS = ['ref\\(|source\\(|config\\(|materialized|unique|not_null|incremental', 'SELECT \\*']
CHECKS = ['Add unique/not_null/relationships tests on models', 'Verify incremental unique_key & partition predicates']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
