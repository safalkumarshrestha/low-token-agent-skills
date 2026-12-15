import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'azure-architect'
SUMMARY = 'Design and manage Microsoft Azure resources and Entra ID.'
EXTENSIONS = ['.tf', '.bicep', '.json', '.yaml']
SIGNALS = ['azurerm_|Microsoft\\.|principalId|roleDefinition|subnet', '0\\.0\\.0\\.0/0|\\*']
CHECKS = ['Audit Entra ID / RBAC least privilege', 'Check resource group isolation & availability zones']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
