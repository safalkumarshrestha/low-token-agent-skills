import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'container-sec'
SUMMARY = 'Harden Dockerfiles, base images, and Kubernetes pod security.'
EXTENSIONS = ['dockerfile', '.yaml', '.yml']
SIGNALS = ['FROM |USER |RUN |securityContext|readOnlyRootFilesystem|capabilities', ':latest|privileged: true|USER root']
CHECKS = ['Run as non-root with read-only root filesystem', 'Pin base image digests & drop Linux capabilities']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
