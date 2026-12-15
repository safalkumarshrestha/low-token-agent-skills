import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'game-dev'
SUMMARY = 'Optimize game loops, shaders, and entity-component systems.'
EXTENSIONS = ['.cs', '.cpp', '.glsl', '.hlsl', '.gd']
SIGNALS = ['Update\\(|FixedUpdate|shader|drawcall|alloc|deltaTime|ecs', 'GetComponent|Instantiate']
CHECKS = ['Eliminate per-frame allocations in Update loops', 'Profile draw calls, batching, and shader complexity']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
