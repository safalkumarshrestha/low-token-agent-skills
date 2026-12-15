import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'gdpr-privacy'
SUMMARY = 'Audit PII handling, consent, retention, and deletion flows.'
EXTENSIONS = ['.py', '.ts', '.sql', '.md']
SIGNALS = ['pii|email|phone|consent|erasure|delete|retention|export|gdpr', 'log.*email|log.*ssn']
CHECKS = ['Ensure PII is masked in logs and encrypted at rest', 'Verify consent tracking & right-to-erasure cascade']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
