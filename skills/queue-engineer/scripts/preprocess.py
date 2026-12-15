import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'queue-engineer'
SUMMARY = 'Design Kafka, RabbitMQ, or SQS async job pipelines.'
EXTENSIONS = ['.py', '.ts', '.go', '.yaml']
SIGNALS = ['kafka|rabbitmq|sqs|dlq|dead.letter|ack|offset|consumer|retry', 'acks=0|auto_commit']
CHECKS = ['Configure DLQ, max retries, and exponential backoff', 'Ensure consumers are idempotent']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
