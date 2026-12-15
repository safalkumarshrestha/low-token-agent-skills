import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'incident-commander'
SUMMARY = 'Coordinate incident triage, mitigation, and status updates.'
EXTENSIONS = ['.md', '.log', '.json', '.yaml']
SIGNALS = ['sev|severity|impact|mitigation|timeline|rollback|owner', 'ERROR|CRITICAL|FATAL']
CHECKS = ['Confirm customer impact, severity, and owner', 'Prioritize mitigation/rollback before root-cause deep dive']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
