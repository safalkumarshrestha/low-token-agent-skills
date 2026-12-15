import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'ab-testing'
SUMMARY = 'Design A/B experiments, sample sizes, and significance tests.'
EXTENSIONS = ['.py', '.sql', '.md', '.json']
SIGNALS = ['variant|control|treatment|p_value|power|sample_size|conversion|mde', 'peeking']
CHECKS = ['Verify sample size/MDE power calculation before launch', 'Check SRM (sample ratio mismatch) & guardrail metrics']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
