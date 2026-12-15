import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'release-manager'
SUMMARY = 'Coordinate release checklists, semver, and rollback plans.'
EXTENSIONS = ['.md', '.yml', '.yaml', 'package.json']
SIGNALS = ['version|semver|changelog|canary|rollback|migration|tag', 'BREAKING']
CHECKS = ['Verify DB migrations are backward-compatible before deploy', 'Confirm rollback procedure & release notes']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
