import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'iam-auditor'
SUMMARY = 'Audit least-privilege roles, policies, and service accounts.'
EXTENSIONS = ['.json', '.tf', '.yaml', '.py']
SIGNALS = ['Policy|Role|Action|Resource|Principal|AssumeRole|ServiceAccount', '\\*:|AdministratorAccess|Owner']
CHECKS = ['Flag wildcard actions/resources & admin bindings', 'Enforce MFA, short-lived creds, and least privilege']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
