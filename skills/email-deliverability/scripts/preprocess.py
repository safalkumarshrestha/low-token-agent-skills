import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'email-deliverability'
SUMMARY = 'Configure SPF, DKIM, DMARC, and transactional templates.'
EXTENSIONS = ['.txt', '.json', '.html', '.py']
SIGNALS = ['spf|dkim|dmarc|unsubscribe|bounce|complaint|bimi|mx', 'v=spf1|p=reject|p=quarantine']
CHECKS = ['Verify SPF, DKIM alignment, and DMARC policy', 'Include one-click List-Unsubscribe & bounce webhook handling']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
