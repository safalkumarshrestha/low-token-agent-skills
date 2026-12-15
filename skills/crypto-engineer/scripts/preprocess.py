import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'crypto-engineer'
SUMMARY = 'Verify encryption, hashing, key rotation, and TLS configs.'
EXTENSIONS = ['.py', '.go', '.ts', '.conf']
SIGNALS = ['aes|gcm|sha256|argon2|bcrypt|rsa|ed25519|tls|hmac|secrets\\.', 'md5|sha1|ecb|random\\.|hardcoded']
CHECKS = ['Replace MD5/SHA1/ECB/math.random with modern primitives', 'Verify key rotation & constant-time MAC comparison']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
