import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'spark-engineer'
SUMMARY = 'Optimize PySpark jobs, partitioning, and shuffle stages.'
EXTENSIONS = ['.py', '.scala', '.sql']
SIGNALS = ['spark\\.|repartition|coalesce|broadcast|cache\\(|persist|shuffle', 'collect\\(|udf\\(']
CHECKS = ['Avoid .collect() on large DataFrames and Python UDFs', 'Broadcast small joins & tune partition sizes']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
