import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'prompt-engineer'
SUMMARY = 'Design deterministic, low-token prompts and evals.'
EXTENSIONS = ['.md', '.txt', '.py', '.yaml', '.json']
SIGNALS = ['system|prompt|few-shot|json|schema|temperature|eval|rubric', 'TODO']
CHECKS = ['Keep instructions deterministic with explicit output schema', 'Minimize prompt tokens & add regression evals']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
