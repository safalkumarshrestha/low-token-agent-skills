import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'frontend-dev'
SUMMARY = 'Build and refine frontend UI components, state, and styles with minimal diffs.'
EXTENSIONS = ['.tsx', '.jsx', '.vue', '.svelte', '.css', '.html']
SIGNALS = ['useState|useEffect|onClick|aria-|className', 'TODO|FIXME']
CHECKS = ['Verify state updates & minimal re-renders', 'Check responsive layout & accessibility']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
