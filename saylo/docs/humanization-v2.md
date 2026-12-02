# Humanization v2 — reconciled rules (creator, Dec 2, 2026)

Sources: "7 patterns that make a faceless script sound AI-written", the Part 3 humanization pass (CashleyFinance system, `docs/script-system.md`), and the Gemini detection notes (`docs/ai-detection-notes.md`). Where they conflict, this file decides.

## The 7 patterns to remove
1. **"It's not just X, it's Y."** If the second half adds no new fact, state the fact plainly.
2. **Signposts** — "Here's the problem", "Remember…", "Hold onto that", "Now, [name]". Trust the order of facts; show a detail clearly when it first appears and come back with a detail, not a reminder.
3. **Repeated place-and-year openers.** At most one "Place, Year." stamp in the VO per video (timestamp CARDS on screen are fine). Start later scenes with a person, an object or an action.
4. **Short dramatic lines left alone.** Keep the turn in the same sentence as its cause.
5. **Slogan lists of three** ("No X, no Y, no Z"). Real lists of real items are fine; if there are three causes, give each its own sentence and fact.
6. **Endings that repeat the start or preach a lesson.** Read first and last paragraphs back to back. End on a last picture the opening didn't give.
7. **Stock openings** ("Picture this", "Imagine", "Have you ever wondered", "Today we're going to", "Welcome back"). Start on something the viewer can almost see.

## Conflicts, resolved
| Conflict | Decision |
|---|---|
| Fragments: detection notes say use them; Part 3 + pattern 4 say don't | **No stand-alone fragments or 1–3 word sentences** (they also break TTS rhythm) |
| Setups: old style sheet said "hold onto that"; pattern 2 bans signposts | **Pattern 2 wins.** Plant with a clear detail; no narrator reminder |
| Part 3 requires ≥3 "but here's the thing"-type transitions per section | **Use rarely, never on a quota** (quota creates pattern 2 and repetition) |
| Part 3: "preserve the premise-stating intro" | That's the CashleyFinance intro. **Saylo keeps the cold open** on a real moment |
| Part 3: no rhetorical questions | Applied. Exception: the outro's direct comment question |
| Sentence length | Mostly **10–30 words**, a few up to ~38; avoid runs of same-length sentences |

## Also from Part 3 (kept)
- No fabricated details; rephrase, don't add.
- Kill AI vocabulary (blocked list in style sheet) + overused descriptors: plethora, myriad, paramount, invaluable, remarkable, significant, substantial, profound, essential, vital.
- Cut hedges ("it's worth noting", "perhaps", "some experts believe"). "Allegedly"/"according to" are legal attribution, not hedges — keep them.
- Vary sentence starters; no paragraph with >2 sentences starting with the same word.
- Replace generic verbs (was/had/made/got/said) with specific ones where it reads naturally.
- Minimize em-dashes; no ellipses.

## Check
`python3 saylo/tools/check_saylo.py script.md` flags patterns 1, 2, 4, 7, rhetorical questions, long sentences and repeated starters.
