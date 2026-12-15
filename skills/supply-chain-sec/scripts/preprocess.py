import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'supply-chain-sec'
SUMMARY = 'Audit dependencies, lockfiles, and CI provenance.'
EXTENSIONS = ['package-lock.json', 'poetry.lock', 'requirements.txt', '.yml']
SIGNALS = ['uses:|sha256|integrity|sbom|provenance|slsa|audit', '@main|@master|curl .*\\|.*sh']
CHECKS = ['Pin GitHub Actions to full commit SHAs', 'Verify lockfile integrity & avoid curl|sh installers']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
