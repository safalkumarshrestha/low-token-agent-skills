import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'svelte-dev'
SUMMARY = 'Build Svelte and SvelteKit components with minimal bundle size.'
EXTENSIONS = ['.svelte', '.ts']
SIGNALS = ['\\$state|\\$derived|\\$effect|\\$:|export let|load\\(', '@html']
CHECKS = ['Keep reactive stores & derived state clean', 'Minimize client JS bundle in SvelteKit routes']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
