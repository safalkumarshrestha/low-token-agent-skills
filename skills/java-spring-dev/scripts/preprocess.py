import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'java-spring-dev'
SUMMARY = 'Build and debug Java and Spring Boot services.'
EXTENSIONS = ['.java', '.xml', '.yml', '.properties']
SIGNALS = ['@RestController|@Service|@Transactional|@Autowired|Optional', 'System\\.out|catch \\(Exception']
CHECKS = ['Check @Transactional boundaries & N+1 queries', 'Prefer constructor injection over field injection']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
