import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'postmortem-writer'
SUMMARY = 'Write blameless postmortems with root cause and action items.'
EXTENSIONS = ['.md', '.log', '.txt']
SIGNALS = ['timeline|root cause|impact|detection|mitigation|action item|owner', 'blame']
CHECKS = ['Keep tone strictly blameless (systems over individuals)', 'Assign owner and due date to every action item']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
