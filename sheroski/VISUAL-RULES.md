# Sheroski: visual rules and how a video gets built

Written from video 02, "The Man Who Made Basketball Unfair (Steph Curry)". Hand this to any new session before it touches an edit.

## Visual rules (the creator's, all in force)

1. **The screen shows what the narrator is saying, line by line.** If he says "Blake Griffin went first", Griffin's draft photo is on screen. If there's no exact shot, use the closest real thing and mark it. Every voiceover line gets its own shot.
2. **Only high quality.** Footage is 1080p, or 720p only when that's the best that exists. Photos are about 1000 px or more for full screen, 640 px or more in a grid. No blurry fan uploads, no junk. If no good video exists (for example the 2004 era), use a sharp photo instead.
3. **Real footage fills the screen.** Graphics only if they look official or are quick (a counter, a date tag, a title card), then straight back to basketball.
4. **Real only.** No AI images or faces of real players. Every quote is real and exact, checked by ear.
5. **Right moment, right era.** Check jersey, season patch, arena, score bug and date before using a clip or photo. A photo from the wrong season gets cut, even if it looks good.
6. **Plays run whole.** No auto freezes, jumps, zooms-to-circles or cut-off plays.
7. **Footage is muted under the voice.** Only clip slots play their own sound, and the voice pauses for them.
8. **The narrator never repeats a clip's quote.** He sets it up before ("...and he didn't dress it up.") or follows it after, and the clip speaks for itself.
9. **Players' real cursing stays in, no bleeps.** The narrator stays clean.
10. **No gags unless they're real and fit.**
11. **Self-review every clip** (frames, jersey, score bug) before handing it over. Show the plan before big changes. **Never render until the creator says so.**
12. **Ask before spending** ElevenLabs or vidIQ credits.

## How video 02 was built, step by step

1. **Script** (`script.md`): 23 paragraphs, a "visual receipts" table (what's on screen per paragraph) and a "clip slots" table (each real clip, the line it plays after, and its length).
2. **Footage gathered** into the Google Drive folder "Shotlist - The Man Who Made Basketball Unfair". Files are coded by paragraph (P02-A, P14-D...). Downloads use yt-dlp at the highest real resolution, skipping YouTube's AI-upscaled "-sr" versions.
3. **Quotes checked** against the real clips. The script was rewritten so the narrator only leads into each clip.
4. **Voiceover** (ElevenLabs, `voiceover-full.mp3`, 15:19). Numbers are spelled out in `voiceover-tts.md` so they read right. The first 3 lines are sped up 10% (`vo-speed.json`) so the hook hits faster. Every line is re-checked by transcription for wrong or missed words, and bad takes are redone. The creator approved it.
5. **Line-by-line shots** (`shots.tsv`): one real visual per voiceover line, by exact Drive file name.
6. **Storyboard** (`storyboard.md`), built from the voiceover timings plus `shots.tsv` plus the clip table. It gives every line's time in the finished video, what's on screen, and where each clip plays and how long the voice pauses. Finished length is about 17:36 (15:19 voice plus 24 clip slots, 137 s).
7. **Build in VideoHub** on the PC, straight from the storyboard. Set clip in/out points by ear while editing. Render only when told.

## Files (repo seanbando/G, folder `sheroski/videos/02-steph-curry-unfair/`)

- `storyboard.md`: the edit, line by line. **Start here.**
- `shots.tsv`: the shot for each line (edit this, then rebuild the storyboard).
- `script.md`: the script, the visuals table and the clip slots.
- `voiceover-full.mp3`, `vo-timings.tsv`: the approved voice and each line's start and end.
- `HANDOFF.md`: the full history and every decision.
