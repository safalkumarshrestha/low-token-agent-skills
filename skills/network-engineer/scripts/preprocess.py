import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'network-engineer'
SUMMARY = 'Diagnose DNS, TCP/IP, TLS, routing, and firewall issues.'
EXTENSIONS = ['.conf', '.yaml', '.json', '.sh']
SIGNALS = ['dns|tls|ssl|tcp|udp|cidr|subnet|route|firewall|port', '0\\.0\\.0\\.0/0|TLSv1\\.0|SSLv3']
CHECKS = ['Verify DNS resolution, TLS chain, and cipher suites', 'Check firewall rules, MTU, and routing tables']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
