import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'media-engineer'
SUMMARY = 'Process audio/video streams with FFmpeg and WebRTC.'
EXTENSIONS = ['.py', '.ts', '.sh', '.c']
SIGNALS = ['ffmpeg|ffprobe|webrtc|hls|dash|codec|bitrate|keyframe|pts|dts', 'libx264|aac']
CHECKS = ['Verify keyframe alignment, audio/video sync, and codecs', 'Check adaptive bitrate ladder & ICE/TURN fallback']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
