import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'monorepo-arch'
SUMMARY = 'Configure Turborepo, Nx, or Bazel monorepo builds.'
EXTENSIONS = ['package.json', 'turbo.json', 'nx.json', 'BUILD.bazel', '.yaml']
SIGNALS = ['workspace|pipeline|dependsOn|outputs|affected|cache', 'circular']
CHECKS = ['Verify task dependency graph & cache output paths', 'Prevent circular package imports across workspaces']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
