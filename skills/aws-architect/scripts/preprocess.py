import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'aws-architect'
SUMMARY = 'Design and optimize AWS cloud architectures and IAM policies.'
EXTENSIONS = ['.tf', '.yaml', '.yml', '.json', '.py']
SIGNALS = ['aws_|arn:aws:|Action|Resource|Principal|Effect', 'Effect.*Allow.*\\*|0\\.0\\.0\\.0/0']
CHECKS = ['Audit IAM least-privilege policies', 'Check multi-AZ resilience & cost drivers']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
