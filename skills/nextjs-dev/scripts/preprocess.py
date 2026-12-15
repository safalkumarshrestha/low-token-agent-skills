import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'nextjs-dev'
SUMMARY = 'Build Next.js App Router pages, server actions, and SSR.'
EXTENSIONS = ['.tsx', '.ts', 'next.config.mjs', 'next.config.ts']
SIGNALS = ['use client|use server|generateMetadata|revalidate|fetch\\(', 'cookies\\(|headers\\(']
CHECKS = ['Keep Client Components minimal; push data fetching to Server', 'Verify cache revalidation & server action auth']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
