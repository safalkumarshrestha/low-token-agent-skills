import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'microservices-arch'
SUMMARY = 'Design service boundaries, sagas, and event-driven flows.'
EXTENSIONS = ['.yml', '.yaml', '.py', '.ts', '.go']
SIGNALS = ['saga|outbox|idempotency|circuit|retry|timeout|event|kafka', '2pc|distributed']
CHECKS = ['Enforce idempotency keys & outbox pattern', 'Verify timeouts, retries with jitter, and circuit breakers']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
