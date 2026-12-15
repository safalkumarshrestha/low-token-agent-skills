import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'csharp-dotnet-dev'
SUMMARY = 'Build and debug C# and .NET Core applications.'
EXTENSIONS = ['.cs', '.csproj', '.json']
SIGNALS = ['async Task|CancellationToken|DbContext|ILogger|record ', '\\.Result|\\.Wait\\(']
CHECKS = ['Avoid blocking .Result/.Wait() on async Tasks', 'Pass CancellationToken through async calls']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
