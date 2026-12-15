import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'cli-architect'
SUMMARY = 'Design ergonomic CLI tools with clear flags and exit codes.'
EXTENSIONS = ['.py', '.go', '.rs', '.ts']
SIGNALS = ['argparse|click|cobra|clap|exit\\(|stderr|stdout|--json|--help', 'input\\(']
CHECKS = ['Support --help, --json, and clear non-zero exit codes', 'Separate machine output (stdout) from diagnostics (stderr)']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
