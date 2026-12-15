import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'threat-modeler'
SUMMARY = 'Run STRIDE threat modeling on architectures and data flows.'
EXTENSIONS = ['.md', '.yaml', '.tf', '.py']
SIGNALS = ['stride|trust boundary|asset|threat|mitigation|spoofing|tampering', 'pii|token|secret']
CHECKS = ['Map trust boundaries, actors, and data flows', 'Pair every STRIDE threat with concrete mitigation']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
