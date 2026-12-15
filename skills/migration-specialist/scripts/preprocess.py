import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'migration-specialist'
SUMMARY = 'Plan zero-downtime database and API migrations.'
EXTENSIONS = ['.sql', '.py', '.ts']
SIGNALS = ['ALTER TABLE|ADD COLUMN|DROP|CREATE INDEX|CONCURRENTLY|backfill|expand', 'LOCK TABLE|NOT NULL']
CHECKS = ['Use expand-contract pattern for zero-downtime migrations', 'Create indexes CONCURRENTLY & batch backfills']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
