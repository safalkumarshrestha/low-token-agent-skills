import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'caching-specialist'
SUMMARY = 'Design Redis/CDN caching strategies and invalidation.'
EXTENSIONS = ['.py', '.ts', '.go', '.conf', '.yaml']
SIGNALS = ['redis|cache|ttl|invalidate|etag|stale-while-revalidate|lru', 'KEYS \\*|FLUSHALL']
CHECKS = ['Define TTL, jitter, and cache invalidation triggers', 'Protect against cache stampede & hot keys']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
