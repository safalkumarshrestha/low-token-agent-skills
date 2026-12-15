import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'auth-specialist'
SUMMARY = 'Implement OAuth2, OIDC, JWT, and RBAC/ABAC securely.'
EXTENSIONS = ['.py', '.ts', '.go', '.json']
SIGNALS = ['oauth|oidc|jwt|rbac|abac|pkce|jwks|session|cookie|csrf', 'alg.*none|verify=False']
CHECKS = ['Enforce PKCE, short-lived tokens, and signature verification', 'Check object-level authorization (IDOR)']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
