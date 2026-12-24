# The NBA's Dumbest Decisions Ever: what's done and what's left

Everything for this video is in the folder `sheroski/videos/dumbest-decisions/` on GitHub (repo `seanbando/G`, branch `claude/determined-wozniak-9k51y9`), and the same files are in the Drive folder `Shotlist - The NBA's Dumbest Decisions Ever`.

- `script.md`: the locked script (P1–P21), the clip slots, the audit, visual receipts, the pinned comment, the Fact Bank (26 facts) and sources.
- `download-clips.ps1`: every YouTube download, named by shot code.
- `shotlist-to-find.md`: every shot by paragraph.
- `WHATS-LEFT.md`: this file.

Editing rules live in Drive: `sheroski-video-editing/SKILL.md` (plus `references/` and `tools/`). Read that first. Writing rules: the Sheroski profile at the bottom of `.claude/skills/staged-narration-writer/SKILL.md` in the repo.

## Done

- Script locked. Titles: main **The NBA's Dumbest Decisions Ever**; A/B tests **The NBA's Most Unforgivable Decisions** and **The Dumbest Decisions the NBA Has Ever Seen**.
- Fact-checked twice (Davis, JR, Simmons and the Nets date were corrected).
- 51 videos downloaded and in Drive (`Shotlist - The NBA's Dumbest Decisions Ever/dumbest-decisions`).

## Left, in order

1. **Download batch three** (bottom of `download-clips.ps1`): the MPJ and Jontay Curious Mike episode (P07-E), plus the two missing Brunson clips (P18-A, P20-A). Upload them to the same Drive folder.
2. ~~Clean up Drive.~~ Done Dec 24: the three loose duplicates went to Drive's trash.
3. **Check every clip** (on the PC, with ffprobe and frames): right player, jersey, game, score bug, no watermark or channel logo, and the real resolution. Weak spots to look at first:
   - P05-A, JR's Game 1 sequence (CLIP 1), is 720p. Look for a 1080p copy.
   - P09-A Darko (CLIP 4), P09-B 2003 draft, and P11-A KG and Pierce intro are 480p. Darko goes in the clean frame and stays short. For KG and Pierce, swap in game footage in Nets black.
   - P20-B Brunson's Finals MVP (CLIP 7) is 720p. P20-B2, the trophy presentation, is 1080p.
4. **Hear the clip-slot quotes on tape, word for word.** If one isn't on tape, rewrite that spot and tell sb.
   - CLIP 2, Ty Lue: "He thought we were up one." It's only confirmed in print. Check P05-D and P05-D2.
   - CLIP 3, Doc Rivers: "I don't know the answer to that right now." (P06-C)
   - CLIP 3B, Jontay on Curious Mike: pick the strongest 6–8 seconds about the ban. Give sb the exact words; nothing goes in the script until sb picks. Anything new he says (like the $500M) needs a source in the Fact Bank first.
   - CLIP 6, Fox: "be able to outrun" Anunoby. (P19-B)
5. **Stills.**
   - Free Wikimedia photos (the cloud chat was rate-limited by Wikimedia, so grab these on the PC from each file's Commons page, "Original file"):
     - Luka: `File:Luka_Doncic_(51177393625).jpg`, Mavs vs Cavs, May 9, 2021, by Erik Drost, CC BY 2.0
     - SGA: `File:OKC_Thunder_at_Washington_Wizards_(51815871018).jpg`, Jan 11, 2022, by All-Pro Reels (check the license on the page)
     - MPJ: `File:Michael_Porter_Nuggets.jpg`, Jan 4, 2020, by All-Pro Reels, CC BY-SA 2.0
     - Jontay: no free photo on Commons. For the "little brother" line, use the two of them side by side from the Curious Mike episode (P07-E).
     - Credit each photographer and license in the description.
   - sb screenshots these 4:
     - the Thunder's July 10, 2019 release
     - the NBA's Ja statement (June 16, 2023)
     - the NBA's Porter ban (April 17, 2024)
     - ESPN's Harrison quote, "I believe that defense wins championships"
   - Keep documents under 8% of runtime, 5 s each at most.
6. **Fix the shot plan** where it breaks the editing rules:
   - Open on real Luka game action at 0:00 (his game-winner over Gobert, P01-A). No press conference or screenshots before 0:30.
   - The "Luka scale" score can't be a meter or stat bar. Build it into something real, like a shot clock or scoreboard.
   - Don't reuse the Jokić video's 41st-pick moment, Taco Bell ticker or "40 names" montage, or the Curry video's 2009 draft shots.
7. **Voiceover**, only after steps 3–4 lock the script: the hype commentator, same as the Curry video (ElevenLabs voice Alex, `yl2ZDV1MzN4HbQJbMihG`, `eleven_v4`, stability 0.5, similarity 0.8, speaker boost on; more in the editing skill's `references/sound.md`). Say the price and get sb's yes first.
8. **Edit, check, render**, following the editing skill: trap music for the modern era, footage silent under the voice, −14 LUFS, every frame checked, and a 1080p render on sb's yes only.
9. **Upload**: unlisted first. Add the thumbnail, a description with chapters, photo credits and "Game footage: NBA … fair use", and the pinned comment from `script.md`.

## sb's standing rules (short)

- Short, plain replies.
- Never download, render or spend credits without a yes. Say the price or the size first.
- Don't change the script or voiceover unless asked. Suggest, then wait.
- No AI images of real players. No source names on screen. Never repeat a shot.
- Every quote real and exact. Never a false claim or an insult to a real person.
