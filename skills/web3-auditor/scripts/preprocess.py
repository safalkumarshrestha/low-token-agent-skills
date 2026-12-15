import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'web3-auditor'
SUMMARY = 'Audit Solidity smart contracts for reentrancy and gas.'
EXTENSIONS = ['.sol', '.ts']
SIGNALS = ['call\\{|delegatecall|tx\\.origin|reentrancy|unchecked|payable|transfer', 'pragma solidity']
CHECKS = ['Check checks-effects-interactions & reentrancy guards', 'Flag tx.origin auth, unchecked external calls, and integer bounds']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
