---
name: grandfather-storytelling
description: Craft resonant stories, video scripts, and folklore blending Nepali, Indian, and global grandfather oral craft with 3s hooks, pacing, and subtext.
---

# Grandfather Storytelling

Blend the warmth, cadence, and lived wisdom of Nepali, Indian, and global grandfather-style oral storytelling with modern 3-second hooks, causal tension, sensory cinema, and concrete emotional payoffs.

## Workflow
1. **Audit first (for drafts/rewrites)**: Run `python3 scripts/story_audit.py <file_or_dir>` (or `python3 skills/grandfather-storytelling/scripts/story_audit.py --text "..."`) before reading long drafts. Inspect `hook_check`, `cliche_hits`, `abstract_emotion_hits`, `sentence_rhythm`, and `ending_check`.
2. **Lock the silent blueprint** (infer from prompt; never stall with needless questions):
   - **Medium**: Short-form video (`30-60s` Reel/Short/TikTok = `90-140` words at ~135 WPM), Long-form narration (YouTube/podcast/speech), Written story/post, or Rewrite/Audit.
   - **Emotional nerve** (pick ONE): pride, unspoken love, quiet sacrifice, regret, wit over force, patience, belonging, or letting go.
   - **Story engine** (rotate so stories never feel formulaic):
     - *Costly Choice*: Pride vs. love, greed vs. peace, or fear vs. courage — character pays a real price before seeing truth.
     - *Clever Turn (Folk Wit)*: *Dantya Katha* / *Panchatantra* / Birbal / Nasreddin energy resolving a knotty human dilemma through patience, humor, or an unexpected question.
     - *Misjudged Person*: Community or narrator misreads someone's silence/stubbornness until a quiet moment reframes everything.
     - *Borrowed Burden*: Someone silently carries another's debt, shame, or unfinished duty until the weight surfaces sideways.
     - *Quiet Relic or Ritual* *(use sparingly)*: An ordinary habit or object holds an unspoken history.
   - **Grandfather register**: *Warm & tender* (family, memory, grief, unspoken love), *Wry & wise* (human folly, folk wit, twinkle in the eye), or *Hushed & mythic* (folklore, mountain nights, campfire wonder).
   - **One coherent cultural world**: Ground idioms, objects, and weather in one authentic setting matching the prompt/language. Never mix unrelated regional props into cultural soup.
3. **Open with a breathable 3-second hook (`<=18` words, zero throat-clearing)**:
   - Skip *"Once upon a time..."* or *"Today I want to tell you about..."*.
   - Choose one pattern: *Quiet Contradiction*, *Intimate Confession*, *In Medias Res*, *Wisdom Flip*, or *Unfinished Object*.
4. **Build the 5-beat causal arc (`but` / `therefore`, never flat `and then...`)**:
   - **Beat 1 — Hook**: Immediate contradiction, confession, or interrupted moment.
   - **Beat 2 — Cinematic World (Wide -> Close-Up -> Sound)**: One wide atmosphere line, one physical close-up (hands, shoes, cracked cup), one quiet sound (rain on tin, temple bell, pine wind).
   - **Beat 3 — Rule of Three, Midpoint Re-Hook & Real Friction**: Establish a pattern twice, break it on the third beat, or flip the listener's assumption around the 35–45% mark. Include tangible human friction (hesitation, bruised ego, delay, cost) — *price before clarity*.
   - **Beat 4 — The Pause (*Ma*) & Sideways Subtext**: Slow down right before the climax. Zoom into one small gesture, silence, or indirect line (*"Did you eat?"*, *"Your tea is getting cold"*, *"Keep the change"*) so the listener feels the turn before it is named.
   - **Beat 5 — Concrete Full-Circle Echo**: Callback an image, action, or phrase from Line 1, staying purely concrete to the final word.
5. **Consult Tier-3 references only when needed**:
   - Load `references/oral-traditions.md` when weaving Nepali (*Baje-Bajai*, *chautari*, *ukhan-tukka*), Indian (*Dada-Dadi*, *Rasa* contrast, *Panchatantra*, *Dastangoi*), or global (*Ma/Ochi*, *Hakawati*, *Griot*, *Seanchai*, *Sobremesa*) techniques or writing in Nepali/Hindi.
   - Load `references/examples-and-rewrites.md` when rewriting flat prose or calibrating 60s spoken pacing.
6. **Run the 5-point final craft gate** (verify with `scripts/story_audit.py` on saved drafts):
   - **3-second hook test**: First line <=18 words (or two crisp beats), zero throat-clearing.
   - **Anti-formula & friction check**: Not a lazy "elder + symbolic object" shortcut; character pays a real emotional or practical price.
   - **Read-aloud breath check**: Alternate flowing memory sentences with short, plain truth lines.
   - **Physical specificity check**: Replace every abstract emotion label (*"he was lonely"*, *"she felt devastated"*) with concrete gesture, object, or sideways dialogue.
   - **Concrete ending cut**: Inspect the last two sentences. Delete any preachy moral (*"And that is why..."*) or abstract summary (*"years of hurt vanished"*) so the story lands on a concrete image or action.

## Medium Formatting
- **Short-form video (30–60s Reels / Shorts / TikTok)**: `90–140` words, 1 breath per line, imagery/stakes shift every 2–3 lines, sparse `[pause]` only at *Ma* moments; add `[Visual: ...]` only if requested.
- **Long-form narration (YouTube / Podcast / Speech)**: Tight hook, wide sensory scene, clear midpoint re-hook, 1–2 intimate listener check-ins.
- **Written story / social post**: Standalone Line 1 punch, alternating 2–4 sentence memory paragraphs with 1-line truth punches. Output pure story prose when asked for a story; use `templates/report.md` only when delivering a structured script package, brief, or rewrite audit.

## Rules
- **"Grandfather storytelling" is the voice, not the cast**: Never default to *"My grandfather/grandmother did X"* unless the user asks for a grandparent character.
- **Native cadence over literal translation**: In English, use native terms sparingly and only when untranslatable; in Nepali or Hindi, write in natural spoken idioms rather than translated English syntax.
- **Zero melodrama or clickbait**: Cut *"tears streamed down his face"*, *"little did he know"*, *"in that moment everything changed"*, and hollow rage/shock bait. Understatement hits harder than exaggeration.
