import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'scraper-engineer'
SUMMARY = 'Build polite, resilient web scrapers and parsers.'
EXTENSIONS = ['.py', '.ts']
SIGNALS = ['robots\\.txt|rate|backoff|retry|beautifulsoup|playwright|lxml|selector', 'verify=False']
CHECKS = ['Respect robots.txt, rate limits, and exponential backoff', 'Use resilient selectors & handle pagination/empty states']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
