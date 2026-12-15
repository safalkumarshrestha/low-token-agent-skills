import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'chaos-engineer'
SUMMARY = 'Design fault-injection experiments for resilience.'
EXTENSIONS = ['.yaml', '.py', '.sh', '.md']
SIGNALS = ['fault|latency|abort|kill|blast_radius|steady_state|rollback', 'prod']
CHECKS = ['Define steady-state hypothesis & automatic abort triggers', 'Start with smallest blast radius in staging/canary']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
