import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'search-engineer'
SUMMARY = 'Tune Elasticsearch/OpenSearch/Meilisearch relevance.'
EXTENSIONS = ['.json', '.py', '.ts']
SIGNALS = ['elasticsearch|opensearch|meilisearch|mapping|analyzer|bm25|fuzziness|boost', 'wildcard|leading']
CHECKS = ['Check analyzer tokenization & exact vs fuzzy field mappings', 'Measure precision/recall with query eval sets']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
