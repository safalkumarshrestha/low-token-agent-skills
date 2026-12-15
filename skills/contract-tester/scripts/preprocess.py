import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'contract-tester'
SUMMARY = 'Verify API producer/consumer contracts with Pact or OpenAPI.'
EXTENSIONS = ['.yaml', '.json', '.ts', '.py']
SIGNALS = ['openapi|pact|consumer|provider|schema|required|additionalProperties', 'breaking']
CHECKS = ['Verify required fields, types, and enum stability', 'Run consumer-driven contract checks in CI']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
