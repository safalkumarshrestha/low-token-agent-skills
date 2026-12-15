import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'devops-sre'
SUMMARY = 'Automate CI/CD, containers, and infrastructure with minimal config and log noise.'
EXTENSIONS = ['.yml', '.yaml', '.tf', 'dockerfile', '.sh']
SIGNALS = ['FROM |RUN |steps:|needs:|resources:|livenessProbe', 'latest|privileged|TODO']
CHECKS = ['Check pinned image tags & resource limits', 'Verify rollback & zero-downtime deployment']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
