import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'gcp-architect'
SUMMARY = 'Design and manage Google Cloud services and IAM.'
EXTENSIONS = ['.tf', '.yaml', '.yml', '.json', '.py']
SIGNALS = ['google_|iam|roles/|serviceAccount|projects/', 'allUsers|allAuthenticatedUsers']
CHECKS = ['Audit GCP IAM roles & service accounts', 'Check VPC/firewall rules & regional redundancy']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
