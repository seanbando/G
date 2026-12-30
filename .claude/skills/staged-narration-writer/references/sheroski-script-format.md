# Sheroski script format (the deliverable)

The script is one Markdown file in `scripts/<slug>.md`, committed and pushed, then sent to the creator. It must read cleanly top to bottom (the creator reads it straight through), and an editor must be able to cut the video from it. See `examples/sheroski-harden-con-artist.md` for the finished example.

## File layout

1. **Header:** title (with "?" if it's an accusation), series and episode, thumbnail.
2. **Legend:**
   - Plain paragraphs = narrator voiceover.
   - 🎬 **CLIP** = real footage with its own audio. The narrator never says the clip's words.
   - 🎨 = on-screen visual, gag or overlay.
   - ⏸️ = freeze-frame or "you make the call" beat.
   - *(check by ear)* = wording as reported in print; confirm against the original before the voiceover.
3. **Sections:** COLD OPEN, one section per chapter or charge, CLOSING ARGUMENT AND VERDICT.
4. **Production notes:** length, clip rules, labelled unproven items, open items.
5. **Description disclaimer.**
6. **Graphics rules.**
7. **Source log.**

## Narration paragraphs

- Plain spoken prose, one moment per paragraph, ready to read aloud.
- Courtroom beats ("Objection.", "Sustained.") can be their own short paragraph.
- Numbers written as spoken ("thirty-six point one") when they're narration.

## Clip slots (inline, right where the clip plays)

Format:

```
Then reporters put the question to Harden himself.

🎬 **CLIP 6** (7 s) · Harden after the Hornets loss, Oct. 25, 2021, asked if he feels like the poster boy:
> "For sure." … "I just ask officials to call what they see." *(check by ear; DON'T cut before the second line)*
```

Each slot gives:
- Number and length in seconds.
- Who, where and when.
- **Exactly what the clip says**, in quotes. Or, for footage without words, what happens ("the go-ahead three over Al Horford, real broadcast call").
- A check tag if the wording comes from print, and any context warning.
- If no video exists: say "quote card if no video exists".

The line before the clip sets it up and does not repeat its words.

## Visual notes

- 🎨 lines right under the paragraph they belong to: overlays ("60 · 10 · 11"), stamps ("OBJECTION", "SUSTAINED", "BOUGHT TWICE"), counters, receipt cards, gags ("FLOP OFF" split screen, the calculator on "Do the math").
- ⏸️ lines for freeze-frames and interactive beats, with the exact sequence (freeze → highlight → hold → replay → reveal).
- Film-room breakdowns list each step and tell the editor where to find the possession (game, date, quarter).

## Graphics rules

- Tweets, headlines, reports and posts: real screenshots only, never recreated.
- Quote cards carry a source line ("Reported by ESPN, 2019").
- Stylized show graphics (receipt cards) carry a source line and look obviously like show graphics, not real documents.
- Unproven items are labelled on screen ("HIS SIDE (REPORTED)", "NEVER PROVEN").

## Description disclaimer (adapt per episode)

> This video is a dramatized mock trial for basketball commentary and entertainment. The "charges," "court," and "verdicts" are fictional. Words like "con," "fraud," and "deception" refer to basketball strategy and public perception, not criminal or financial wrongdoing. Quotes and footage are real and sourced; opinions are labelled as opinions.

## Source log

A table at the end: every claim that could hurt someone's reputation, with the link(s) behind it. Include fines, accusations, quotes, records, allegations and any stat used against the player.

## Length

- Pace: about 185 words per minute.
- Count only narration words (not clip quotes, labels or visual notes).
- Add clip and freeze-frame time separately (about 2 minutes in the Harden episode).
- Don't inflate the narration to hit a runtime. Cut a paragraph only if it doesn't move a charge forward.

## Audit (in the production notes or after the script)

- Locked structure.
- Hook test with real word counts.
- The five checks (transplant, swap, coupling, AI-tell scan, planting and facts).
- Corrections applied.
- Items still unverified.
