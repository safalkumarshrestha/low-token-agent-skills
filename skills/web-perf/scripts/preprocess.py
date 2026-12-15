import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'web-perf'
SUMMARY = 'Audit Core Web Vitals, bundle size, and rendering bottlenecks.'
EXTENSIONS = ['.tsx', '.js', '.ts', '.html', '.css']
SIGNALS = ['lazy|preload|defer|LCP|CLS|INP|bundle|import\\(|Image', 'document\\.write|sync']
CHECKS = ['Audit LCP, CLS, INP, and large JS chunks', 'Ensure images have dimensions & lazy loading']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
