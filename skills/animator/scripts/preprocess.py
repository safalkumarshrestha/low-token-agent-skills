import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'animator'
SUMMARY = 'Design 2D/3D and UI animations with timing, easing, and keyframe specs.'
EXTENSIONS = ['.css', '.scss', '.tsx', '.ts', '.json']
SIGNALS = ['@keyframes|animation|transition|cubic-bezier|spring|duration|fps|lottie', 'linear|ease']
CHECKS = ['Define duration, fps, key poses, and easing curves', 'Keep animations GPU-composited (transform/opacity) and accessible']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
