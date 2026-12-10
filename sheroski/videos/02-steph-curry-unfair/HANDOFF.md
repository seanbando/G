# Sheroski 02: where it stands (read this first on any PC)

Updated 2026-12-10. On a new PC, open this repo in Claude Code and say: "Read sheroski/videos/02-steph-curry-unfair/HANDOFF.md and continue the video."

## The video
- Title: **The Man Who Made Basketball Unfair (Steph Curry)**
- Structure: Curry on trial (charge, exhibits, witnesses, defense, verdict), with witness scenes from players' eyes. The viewer is the jury.
- Voice: "a", the hype commentator. ElevenLabs voice Alex (`yl2ZDV1MzN4HbQJbMihG`, model `eleven_v4`, stability 0.5, similarity 0.8, speaker boost, about 191 wpm). Tool: `sheroski/tools/generate_vo.py`.
- Script: `script.md` (P1-P23, 2,599 words, 16 clip slots). Facts: `stage-2.md`. Sources: `sourcing-guide.md`. What to find: `shotlist-to-find.md`.

## Order of work (creator's rule)
1. Gather ALL footage, clips, stills and photos first.
2. Check each file (resolution 1080p+, right game, jersey, score bug, date).
3. Adjust the script to what the real footage and quotes say (exact words by ear).
4. Only then make the voiceover. It costs about 33,000 ElevenLabs characters: ask the creator before spending.
5. Build the film in VideoHub (`C:/Users/owner/VideoHub`), preview with `hub_live`, render only when asked.

## Done
- Script through 5 fact-check rounds. Last round fixed: P2 numbers (22.4 → 34.6 → 37.6 in 2024-25, about 15 more attempts a night; no season count), P13 claim, P16 = Exhibit three, P17 = Exhibit four, P18 pronoun, stronger defense in P19-P20 (hand-check ban 2004; attempts 16 → 18 by 2007-08, flat 4 seasons, climb again in 2012-13 when Curry made 272), P21 oblique injury, P23.
- "That's unfair" (NBC call, Paris France final, file `P16-B France final minutes part 03.mp4`) used twice: slot 1b in the cold open and slot 6b in P16.
- 7 witness clips written in (slots 10-16): Shumpert, Siakam, Derrick White, Austin Reaves, LeBron, Klay, Kobe. Cut them from the ORIGINAL shows (list in shotlist, codes W-01 to W-07), not from the Mr Sports compilation.
- 38 free Wikimedia photos in Drive subfolder "Photos - Wikimedia (free, credit in description)" with CREDITS.md (credits go in the YouTube description). Local copies in `photos/` (not in git, they're in Drive).
- Weak photos: P02-D2 (bench, no Draymond), P08-F (anthem flag), P11-D/E (Feb 2022 ASG, tiny, not MSG night), P18-F (Butler in background).

## Drive
- Folder: "@Sheroski" → "Shotlist - The Man Who Made Basketball Unfair " (id 1DJ0xkmGyuIQQcC9BhBk3XH7FOE_cCHBO). The creator uploads files named with shotlist codes.
- Video 1 folder (id 1Ud1JLAJAEBJPKN1ZEsKwpBEKTSWYeNGE) has reusable clips (win No. 73, curry 36 vs OKC, curry 42 vs MIA, halfcourt, warmup).
- The Drive connector can't download files over 10 MB. For videos, the creator downloads the folder as a zip to Downloads, and Claude unzips and checks from there.
- Checked so far: P21-B box score matches the script (47, 30:39, 14-21, 9-12, 10-11, Bassey 14). P03-B, P13-C, P16-C good. P08-C shows "Houston Rockets" under Durant's name: crop it. P10-D is a 2020-21 game photo, not a scoring-title graphic.

## Still missing (check the Drive list against shotlist-to-find.md)
- Clip slots: P02-C (Mark Jackson ABC), P06-A (OKC game-winner, long version), P08-D (Durant intro presser), P15-B ("It sucks"), the 7 witness originals W-01 to W-07.
- Screenshots: P01-A Bat-signal, P18-B face-swap + "What is wrong with you?", P18-C Last Dragon, P14-C Draymond "my mans", P09-A Durant tweets.
- Quotes to confirm by ear: Mark Jackson, Popovich "circus", Barkley, "superpowers", "That's unfair".

## Creator's standing rules
- Real footage fills the screen; graphics only if official-looking or quick, then back to basketball.
- Plays run whole under commentary; no auto freezes, jumps or circles.
- Footage is muted under the voice; only clip slots play their own sound.
- Players' real cursing stays in, no bleeps. The narrator stays clean.
- No gags unless they're real and fit. Never AI images or faces of real players. Every quote real and exact.
- Ask before spending ElevenLabs or vidIQ credits. Never commit `elevenlabs-key.txt` or "api key elevenlabs.docx".
- Self-review every clip (frames, jersey, score bug) before handing over; show the plan before big changes.
