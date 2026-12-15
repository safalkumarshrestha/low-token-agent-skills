import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'seo-specialist'
SUMMARY = 'Optimize semantic HTML, metadata, sitemaps, and structured data.'
EXTENSIONS = ['.html', '.tsx', '.xml', '.txt']
SIGNALS = ['<title|<meta|canonical|og:|ld\\+json|sitemap|robots|h1', 'noindex|nofollow']
CHECKS = ['Verify unique title/description, canonical URL, and H1', 'Check JSON-LD schema & robots/sitemap rules']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
