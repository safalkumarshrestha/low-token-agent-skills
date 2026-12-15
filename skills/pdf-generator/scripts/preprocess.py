import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'pdf-generator'
SUMMARY = 'Generate accessible, pixel-accurate PDFs and invoices.'
EXTENSIONS = ['.py', '.ts', '.html', '.css']
SIGNALS = ['pdf|@page|page-break|font|table|margin|weasyprint|puppeteer|reportlab', 'overflow']
CHECKS = ['Control pagination with break-inside: avoid & @page margins', 'Embed fonts & verify accessibility/text selection']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
