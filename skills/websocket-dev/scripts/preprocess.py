import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'websocket-dev'
SUMMARY = 'Build real-time WebSocket servers with heartbeats and rooms.'
EXTENSIONS = ['.py', '.ts', '.go']
SIGNALS = ['websocket|ws|ping|pong|heartbeat|reconnect|room|broadcast|backpressure', 'while True']
CHECKS = ['Implement heartbeat ping/pong & exponential reconnect', 'Bound per-connection send queues for slow clients']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
