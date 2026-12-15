import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'linux-admin'
SUMMARY = 'Troubleshoot Linux systems, systemd, permissions, and processes.'
EXTENSIONS = ['.sh', '.conf', '.service', '.log']
SIGNALS = ['systemctl|chmod|chown|iptables|journalctl|oom|ulimit', 'chmod 777|rm -rf']
CHECKS = ['Check service unit limits & permissions', 'Inspect logs, disk, and process/port state']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
