"""Low-token deterministic craft auditor for grandfather-storytelling drafts and briefs."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

SKILL = "grandfather-storytelling"
SUMMARY = "Audit story drafts and briefs against grandfather-storytelling hook, pacing, subtext, and concrete ending rules."

THROAT_CLEARING_RE = re.compile(
    r"^\s*(once upon a time|today i want to tell you|let me tell you a story|in a world where|have you ever wondered|this is a story about)\b",
    re.IGNORECASE,
)

CLICHE_PATTERNS = [
    ("melodrama_tears", re.compile(r"\btears streamed down\b|\bwept uncontrollably\b|\beyes welled up with tears\b", re.IGNORECASE)),
    ("melodrama_spoiler", re.compile(r"\blittle did (?:he|she|they|i) know\b", re.IGNORECASE)),
    ("melodrama_pivot", re.compile(r"\bin that moment,?\s*everything changed\b|\bnothing was ever the same\b", re.IGNORECASE)),
    ("preachy_moral", re.compile(r"\band that(?:'s| is) why\b|\bthe moral of the story\b|\bthat taught me that\b|\bwe should always remember\b", re.IGNORECASE)),
    ("flat_sequence", re.compile(r"\band then\b", re.IGNORECASE)),
]

ABSTRACT_EMOTION_RE = re.compile(
    r"\b(?:he|she|they|i|we|it)\s+(?:was|were|felt|became|grew)\s+"
    r"(?:very\s+|so\s+|deeply\s+|extremely\s+)?"
    r"(?:sad|lonely|happy|angry|furious|devastated|heartbroken|guilty|ashamed|proud|grateful|anxious|scared|hopeless)\b",
    re.IGNORECASE,
)

ABSTRACT_ENDING_RE = re.compile(
    r"(?:\bthat(?:'s| is) why\b|\bmoral of\b|\btaught me\b|\bnever forget\b|\bchanged forever\b|\bhurt vanished\b|\bforgave everything\b|\band lived happily\b)",
    re.IGNORECASE,
)

MAX_BYTES = 256 * 1024
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}


def _split_sentences(text: str) -> list[str]:
    clean = re.sub(r"\[(?:pause|beat|visual:[^\]]*)\]", " ", text, flags=re.IGNORECASE)
    parts = [s.strip() for s in re.split(r"(?<=[.!?।])\s+|\n+", clean) if s.strip()]
    return [p for p in parts if re.search(r"[A-Za-z0-9\u0900-\u097F]", p)]


def _word_count(text: str) -> int:
    clean = re.sub(r"\[(?:pause|beat|visual:[^\]]*)\]", " ", text, flags=re.IGNORECASE)
    return len(re.findall(r"[A-Za-z0-9'\u0900-\u097F-]+", clean))


def audit_story_text(text: str, source: str = "inline") -> dict:
    """Analyze a story or spoken script against grandfather-storytelling craft rules."""
    lines = text.splitlines()
    sentences = _split_sentences(text)
    total_words = _word_count(text)
    spoken_seconds = round(total_words / 2.25) if total_words else 0  # ~135 WPM spoken cadence

    first_unit = sentences[0] if sentences else ""
    hook_words = _word_count(first_unit)
    throat_clear = bool(THROAT_CLEARING_RE.search(first_unit))
    hook_ok = bool(first_unit) and hook_words <= 18 and not throat_clear

    sent_lengths = [_word_count(s) for s in sentences] if sentences else [0]
    avg_sent_words = round(sum(sent_lengths) / max(len(sent_lengths), 1), 1)
    max_sent_words = max(sent_lengths)
    short_punch_count = sum(1 for n in sent_lengths if 1 <= n <= 8)
    long_flow_count = sum(1 for n in sent_lengths if n >= 15)

    cliche_hits: list[dict] = []
    abstract_emotion_hits: list[dict] = []
    for idx, line in enumerate(lines, start=1):
        for label, pat in CLICHE_PATTERNS:
            m = pat.search(line)
            if m and len(cliche_hits) < 15:
                cliche_hits.append(
                    {"type": label, "line": idx, "match": m.group(0)[:40], "snippet": line.strip()[:100]}
                )
        for m in ABSTRACT_EMOTION_RE.finditer(line):
            if len(abstract_emotion_hits) < 15:
                abstract_emotion_hits.append(
                    {"line": idx, "match": m.group(0)[:40], "snippet": line.strip()[:100]}
                )

    last_unit = sentences[-1] if sentences else ""
    ending_abstract = bool(ABSTRACT_ENDING_RE.search(last_unit))

    if total_words == 0:
        medium_fit = "empty"
    elif 90 <= total_words <= 145:
        medium_fit = "short-form-video (30-60s)"
    elif total_words < 90:
        medium_fit = "micro-hook / ultra-short"
    elif total_words <= 450:
        medium_fit = "social-post / short-tale"
    else:
        medium_fit = "long-form-narration / fiction"

    issues: list[str] = []
    if not hook_ok:
        if throat_clear:
            issues.append("Hook contains throat-clearing; open directly on contradiction, confession, or action.")
        elif hook_words > 18:
            issues.append(f"First sentence is {hook_words} words (target <=18 words for a 3-second spoken hook).")
    if cliche_hits:
        issues.append(f"Found {len(cliche_hits)} cliche/flat-sequence marker(s); replace with concrete action or 'but/therefore' turns.")
    if abstract_emotion_hits:
        issues.append(f"Found {len(abstract_emotion_hits)} abstract emotion label(s); convert to physical gesture, object, or sideways subtext.")
    if ending_abstract:
        issues.append("Final sentence reads like a moral or abstract summary; cut to a concrete image or action.")
    if len(sentences) >= 4 and (short_punch_count == 0 or long_flow_count == 0):
        issues.append("Vary sentence rhythm: alternate flowing memory lines (>=15w) with short plain truth punches (<=8w).")

    return {
        "status": "ok",
        "skill": SKILL,
        "mode": "audit",
        "source": source,
        "word_count": total_words,
        "sentence_count": len(sentences),
        "estimated_spoken_seconds": spoken_seconds,
        "medium_fit": medium_fit,
        "hook_check": {
            "pass": hook_ok,
            "words": hook_words,
            "throat_clearing": throat_clear,
            "first_sentence": first_unit[:120],
        },
        "sentence_rhythm": {
            "avg_words": avg_sent_words,
            "max_words": max_sent_words,
            "short_punches_le_8w": short_punch_count,
            "flowing_lines_ge_15w": long_flow_count,
        },
        "cliche_hits": cliche_hits,
        "abstract_emotion_hits": abstract_emotion_hits,
        "ending_check": {
            "pass": bool(last_unit) and not ending_abstract,
            "abstract_or_moral_flag": ending_abstract,
            "last_sentence": last_unit[:120],
        },
        "issues": issues,
        "pass": len(issues) == 0 and total_words > 0,
    }


def _brief_response(query: str) -> dict:
    q = query.lower()
    if any(k in q for k in ("reel", "short", "tiktok", "30s", "60s", "hook")):
        medium = "short-form-video (90-140 words, ~135 WPM)"
    elif any(k in q for k in ("youtube", "podcast", "speech", "keynote")):
        medium = "long-form-narration (350-1200+ words with midpoint re-hook)"
    else:
        medium = "written-story-or-post (standalone L1 hook + alternating memory/truth beats)"
    refs = []
    if any(k in q for k in ("nepali", "indian", "hindi", "folklore", "dastangoi", "panchatantra", "baje", "dada")):
        refs.append("references/oral-traditions.md")
    if any(k in q for k in ("rewrite", "flat", "polish", "example", "script")):
        refs.append("references/examples-and-rewrites.md")
    return {
        "status": "ok",
        "skill": SKILL,
        "mode": "brief",
        "summary": SUMMARY,
        "query": query,
        "recommended_medium": medium,
        "recommended_references": refs,
        "checks": [
            "3-second hook <=18 words with zero throat-clearing",
            "Separate narrator voice from subject; rotate story engines",
            "Use 'but/therefore' friction + price before clarity",
            "Replace emotion labels with physical gesture or sideways subtext",
            "End on a concrete image or action (cut morals/abstract summaries)",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit story drafts or plan grandfather-storytelling briefs.")
    parser.add_argument("target", nargs="*", help="Story file, directory of .md/.txt drafts, or brief text")
    parser.add_argument("--text", help="Inline story draft text to audit")
    args = parser.parse_args()

    if args.text is not None:
        print(json.dumps(audit_story_text(args.text, source="inline"), indent=2, ensure_ascii=False))
        return

    if not args.target:
        print(json.dumps(_brief_response("general storytelling brief"), indent=2))
        return

    joined = " ".join(args.target)
    candidate = pathlib.Path(args.target[0])
    if candidate.is_file():
        if candidate.stat().st_size > MAX_BYTES:
            print(json.dumps({"status": "error", "message": f"File exceeds {MAX_BYTES} bytes: {candidate}"}))
            sys.exit(1)
        content = candidate.read_text(encoding="utf-8", errors="ignore")
        print(json.dumps(audit_story_text(content, source=str(candidate)), indent=2, ensure_ascii=False))
    elif candidate.is_dir():
        drafts = []
        for fp in sorted(candidate.rglob("*")):
            if any(part in SKIP_DIRS for part in fp.parts) or not fp.is_file():
                continue
            if fp.suffix.lower() not in {".md", ".txt"} or fp.stat().st_size > MAX_BYTES:
                continue
            drafts.append(audit_story_text(fp.read_text(encoding="utf-8", errors="ignore"), source=str(fp.relative_to(candidate))))
            if len(drafts) >= 10:
                break
        print(json.dumps({"status": "ok", "skill": SKILL, "mode": "directory", "drafts_audited": len(drafts), "results": drafts}, indent=2, ensure_ascii=False))
    else:
        print(json.dumps(_brief_response(joined), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
