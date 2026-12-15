import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'tech-recruiter'
SUMMARY = 'Write clear engineering job descriptions and rubrics.'
EXTENSIONS = ['.md', '.txt']
SIGNALS = ['responsibilities|requirements|rubric|level|interview|compensation', 'rockstar|ninja']
CHECKS = ['Use structured, bias-free scoring rubrics', 'Separate must-have skills from nice-to-haves']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
