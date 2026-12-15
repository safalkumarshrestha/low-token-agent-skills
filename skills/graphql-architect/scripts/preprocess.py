import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'graphql-architect'
SUMMARY = 'Design GraphQL schemas, resolvers, and dataloader batching.'
EXTENSIONS = ['.graphql', '.gql', '.ts', '.py']
SIGNALS = ['type Query|type Mutation|resolver|DataLoader|depth|complexity', 'N\\+1|TODO']
CHECKS = ['Add DataLoader batching to prevent N+1 queries', 'Enforce query depth/complexity limits']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
