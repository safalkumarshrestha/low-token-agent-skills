import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'terraform-iac'
SUMMARY = 'Write modular, idempotent Terraform infrastructure as code.'
EXTENSIONS = ['.tf', '.tfvars', '.hcl']
SIGNALS = ['resource |module |provider |variable |output |backend ', '0\\.0\\.0\\.0/0|prevent_destroy']
CHECKS = ['Check remote state locking & module versions', 'Verify no destructive plan diffs or open CIDRs']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
