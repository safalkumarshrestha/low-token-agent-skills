import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'vue-dev'
SUMMARY = 'Build Vue 3 Composition API components and Pinia stores.'
EXTENSIONS = ['.vue', '.ts']
SIGNALS = ['<script setup|ref\\(|reactive\\(|computed\\(|watch\\(|defineStore', 'v-html']
CHECKS = ['Use <script setup> with typed props/emits', 'Avoid mutating reactive props directly']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
