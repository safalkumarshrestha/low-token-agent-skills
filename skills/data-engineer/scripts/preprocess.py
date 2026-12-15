import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'data-engineer'
SUMMARY = 'Design SQL schemas, ETL pipelines, and query optimizations.'
EXTENSIONS = ['.sql', '.py', '.yml']
SIGNALS = ['CREATE TABLE|SELECT|JOIN|GROUP BY|PARTITION|airflow|dag', 'SELECT \\*|CROSS JOIN']
CHECKS = ['Check partition keys, indexes, and join cardinality', 'Verify idempotency & schema evolution']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
