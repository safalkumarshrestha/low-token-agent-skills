import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'fine-tuning-eng'
SUMMARY = 'Prepare datasets and LoRA/QLoRA fine-tuning runs.'
EXTENSIONS = ['.py', '.jsonl', '.yaml']
SIGNALS = ['lora|qlora|peft|dataset|epoch|lr|learning_rate|eval_loss', 'messages|prompt|completion']
CHECKS = ['Validate JSONL formatting & train/eval split', 'Monitor eval loss for overfitting & rank/alpha config']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
