import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'vector-db-eng'
SUMMARY = 'Optimize pgvector, Pinecone, Qdrant, or Milvus indexes.'
EXTENSIONS = ['.py', '.sql', '.yaml', '.json']
SIGNALS = ['pgvector|hnsw|ivfflat|pinecone|qdrant|milvus|ef_search|dimension', 'cosine|l2|dot']
CHECKS = ['Match index metric (cosine/L2/dot) to embedding model', 'Tune HNSW ef_search/m & metadata pre-filters']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
