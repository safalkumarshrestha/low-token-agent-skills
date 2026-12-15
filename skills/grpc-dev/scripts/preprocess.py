import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'grpc-dev'
SUMMARY = 'Design Protocol Buffers and high-throughput gRPC services.'
EXTENSIONS = ['.proto', '.go', '.py', '.ts']
SIGNALS = ['syntax =|service |rpc |message |stream |deadline|status\\.', 'reserved|optional']
CHECKS = ['Keep proto field numbers backwards-compatible', 'Set RPC deadlines & structured gRPC status codes']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
