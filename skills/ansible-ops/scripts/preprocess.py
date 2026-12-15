import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'ansible-ops'
SUMMARY = 'Automate server provisioning and configuration with Ansible.'
EXTENSIONS = ['.yml', '.yaml', '.ini', '.j2']
SIGNALS = ['hosts:|tasks:|roles:|handlers:|become:|notify:', 'shell:|command:']
CHECKS = ['Ensure tasks are idempotent (avoid raw shell)', 'Verify vault encryption for secrets']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
