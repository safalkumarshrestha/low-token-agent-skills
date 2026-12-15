import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'mobile-dev'
SUMMARY = 'Build and debug iOS, Android, React Native, or Flutter mobile apps.'
EXTENSIONS = ['.swift', '.kt', '.dart', '.tsx', '.ts']
SIGNALS = ['Navigator|ViewController|Scaffold|AsyncStorage|useEffect|Permission', 'TODO|FIXME']
CHECKS = ['Check offline/network error states', 'Verify lifecycle & permission handling']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
