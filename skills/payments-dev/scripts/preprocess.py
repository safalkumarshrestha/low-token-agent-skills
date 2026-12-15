import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'payments-dev'
SUMMARY = 'Integrate Stripe/payment webhooks with idempotency.'
EXTENSIONS = ['.py', '.ts', '.go', '.java']
SIGNALS = ['stripe|webhook|idempotency|signature|construct_event|refund|currency|cents', 'float\\(|amount']
CHECKS = ['Verify webhook HMAC signatures & idempotency keys', 'Store monetary amounts in integer minor units (never float)']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
