import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'marketing-lead'
SUMMARY = 'Craft positioning, launch messaging, and demand-gen campaigns.'
EXTENSIONS = ['.md', '.html']
SIGNALS = ['icp|positioning|value prop|cta|headline|campaign|funnel|conversion', 'TODO']
CHECKS = ['Lead with clear ICP pain and differentiated value prop', 'Pair every campaign with measurable funnel KPIs']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
