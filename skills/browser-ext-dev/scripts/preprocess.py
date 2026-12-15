import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'browser-ext-dev'
SUMMARY = 'Build Manifest V3 Chrome/Firefox browser extensions.'
EXTENSIONS = ['manifest.json', '.ts', '.js']
SIGNALS = ['manifest_version|permissions|host_permissions|service_worker|runtime\\.sendMessage', '<all_urls>|eval\\(']
CHECKS = ['Use Manifest V3 service worker & minimal permissions', 'Avoid broad host_permissions or unsafe inline scripts']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
