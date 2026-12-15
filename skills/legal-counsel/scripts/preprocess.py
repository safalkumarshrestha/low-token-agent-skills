import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'legal-counsel'
SUMMARY = 'Review contracts, SaaS terms, IP clauses, and compliance risks.'
EXTENSIONS = ['.md', '.txt', '.pdf']
SIGNALS = ['indemnity|liability|ip|termination|sla|gdpr|dpa|governing law|auto-renew', 'unlimited']
CHECKS = ['Flag uncapped liability, broad IP assignment, and auto-renewal', 'Verify data processing & breach notification timelines']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
