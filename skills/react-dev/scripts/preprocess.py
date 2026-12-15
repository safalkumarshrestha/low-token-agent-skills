import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'react-dev'
SUMMARY = 'Build modular React components and hooks with minimal re-renders.'
EXTENSIONS = ['.tsx', '.jsx', '.ts']
SIGNALS = ['useState|useEffect|useMemo|useCallback|React\\.memo|key=', 'index\\)|dangerouslySetInnerHTML']
CHECKS = ['Verify hook dependency arrays & stable keys', 'Prevent unnecessary re-renders & prop drilling']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
