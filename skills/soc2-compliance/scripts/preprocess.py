import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'soc2-compliance'
SUMMARY = 'Map controls, evidence, and audit readiness for SOC 2.'
EXTENSIONS = ['.md', '.yaml', '.tf', '.json']
SIGNALS = ['cc6|cc7|control|evidence|encryption|audit_log|mfa|retention', 'TODO']
CHECKS = ['Map technical controls to Trust Services Criteria', 'Identify verifiable automated evidence sources']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
