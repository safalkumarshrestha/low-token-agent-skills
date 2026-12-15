import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'appsec-engineer'
SUMMARY = 'Audit auth, secrets, dependencies, and OWASP risks with minimal false positives.'
EXTENSIONS = ['.py', '.ts', '.js', '.go', '.java', '.env']
SIGNALS = ['secret|token|password|api_key|eval\\(|exec\\(|SELECT .*\\+|innerHTML', 'verify=False|shell=True']
CHECKS = ['Check auth/authz enforcement on every entry point', 'Flag injection, XSS, and hardcoded secrets']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
