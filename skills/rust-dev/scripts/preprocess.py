import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'rust-dev'
SUMMARY = 'Write safe, idiomatic Rust with minimal allocations.'
EXTENSIONS = ['.rs', '.toml']
SIGNALS = ['unsafe |unwrap\\(|expect\\(|clone\\(|async fn|Result<|Option<', 'TODO|panic!']
CHECKS = ['Minimize .clone() and avoid .unwrap() in prod paths', 'Verify lifetime/ownership & error propagation']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
