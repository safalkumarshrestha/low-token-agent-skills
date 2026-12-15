import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'finops-analyst'
SUMMARY = 'Audit cloud spend, idle resources, and cost anomalies.'
EXTENSIONS = ['.tf', '.yaml', '.json', '.csv']
SIGNALS = ['instance_type|sku|tier|retention|replica|autoscale|storage', 'xlarge|2xlarge|unattached|idle']
CHECKS = ['Flag oversized or idle compute/storage resources', 'Verify log retention & autoscaling bounds']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
