import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'system-design-engineer'
SUMMARY = 'Design scalable, fault-tolerant distributed systems, data flows, and capacity plans.'
EXTENSIONS = ['.md', '.yaml', '.py', '.go', '.tf']
SIGNALS = ['qps|latency|p99|shard|partition|replica|cache|queue|consistency|spof', 'bottleneck']
CHECKS = ['Estimate QPS, storage, bandwidth, and failure modes', 'Identify single points of failure, sharding keys, and trade-offs']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
