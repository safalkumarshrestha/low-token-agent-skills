import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'state-machine-dev'
SUMMARY = 'Model complex workflows with XState or finite state machines.'
EXTENSIONS = ['.ts', '.py', '.json']
SIGNALS = ['state|transition|event|guard|action|xstate|initial|final', 'if .*status']
CHECKS = ['Verify every state has valid exit transitions & no deadlocks', 'Guard invalid transitions explicitly']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
