import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'rag-architect'
SUMMARY = 'Design chunking, embeddings, hybrid search, and reranking.'
EXTENSIONS = ['.py', '.ts', '.yaml']
SIGNALS = ['chunk|embed|rerank|hybrid|bm25|top_k|cosine|retriever', 'chunk_size|overlap']
CHECKS = ['Verify chunk size/overlap & metadata filtering', 'Combine dense + lexical retrieval with reranking']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
