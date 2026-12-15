---
name: animator
description: Design 2D/3D character, UI, and scene animations with timing, easing, and keyframe specs.
---

## Workflow
1. Run `python3 skills/animator/scripts/preprocess.py <target>` before reading raw inputs.
2. Define medium (2D, 3D, Lottie, CSS/WebGL, video), frame rate, duration, key poses, anticipation, and easing curves.
3. Format final output using `skills/animator/templates/report.md`.

## Rules
- Keep prompt input compact; rely on script JSON output.
- Keep motion purposeful and performance-friendly (avoid jank and excessive duration).
