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

## Update 2026-12-12 (cloud session, no PC attached)
Drive now has the Dec 11 uploads: subfolders "Clips - downloaded (witnesses and must-haves)" and "Screenshots - stats and headlines (receipts)" (N-02 to N-09). Videos could not be checked from the cloud (over 10 MB); the stills and screenshots below were checked.

**Checked and good**
- P01-A Bat-signal = `curry batlogo.png`: Butler's post, Chase Center, Apr 27, 2025 (the day after the Game 3 win), caption "thanks batman and team. excluding buddy", tags stephencurry30. Matches P1.
- P18-B face-swap = `curry faceswap butler.png`: Butler post, Amsterdam, Aug 7, caption "batman posted in amsterdam."; Curry's comment "What is wrong with you 😂" (no question mark in the original). Matches P18.
- N-02 bref league averages: 22.4 (2014-15), 37.6 (2024-25), 16.0 / 16.9 / 18.1 (2005-08), flat ~18 for 4 seasons, 20.0 in 2012-13. Matches P2, P19-P20, P23.
- N-03 draft picks 1-10: matches P3.
- N-07 / N-08 CBS (Jul 2, 2024): Klay asked Curry not to pressure the team; No. 11 to be retired. Matches P15.
- `Kobe Curry & Draymond .jpg`: Lakers vs Warriors at Staples, Kobe's era, Curry guarding him, Draymond behind. Good still for P23 (editorial photo, not Commons).
- `draymond and seth curry .jpg`: Draymond talking to Seth (Blazers #31), 2019 WCF at Portland. Good for P14, but it is NOT P14-C (the "my mans" Instagram story is still missing).
- P15-C = `Klay Thompson (22 Points) Highlights vs. Warriors November 12, 2024.mp4` (his first game back at Chase Center).

**Fixed in the script**
- P17: N-09 (NBA.com 2024-25) shows LaMelo Ball ranked first at 11.2 three-point attempts a game, level with Curry's 11.2. Changed "took more threes per game than anybody" to "took as many threes per game as anybody". stage-2 fact 15 updated.

**Problems to look at**
- P03-A draft all-access is VERTICAL. It won't fill a 16:9 frame; still need the horizontal broadcast (P03-C picks 1-6 too).
- P17-C is "Butler Bulls debut": the shotlist wants his first WARRIORS game (Feb 2025).
- `curry ai luka vid v2.mp4` (19 MB, unchecked) should be Butler's real Last Dragon post (P18-C). Use it only as a screen-recorded post with his account name and date showing, never as our own footage.
- N-04 "curry 54 at msg 2013 (AI upscaled 1080)": an upscale of real footage, not generated, but check it for smeared faces or numbers before using.
- W-07 Kobe is a re-upload; W-07b ESPN E60 2016 (720p) may hold the original quote, so find it there by ear.

**Still missing**
- Clips: P15-B "It sucks" (Malika Andrews, July 2024), P14-B "superpowers", P09-C "slipped up", P04-F Barkley on TNT.
- Screenshots: P09-A Durant tweets, P14-C Draymond "my mans" story, P04-E Barkley shirt photo.
- Footage: P02-A/B wide threes (2014-15 and recent), P03-C picks 1-6, P03-D Davidson, P03-E ankle, P04-A/C/D 2015 title run, P05-A 402 montage, P06-B/P07-A OKC game (may be inside P06-A2, check), P08-E 2017/18 clinchers, P09-D Durant on the Nets, P10-A hand injury, P12-A Ray Allen threes, P15-A Splash montage, P17-B traps, P19-A Seven Seconds Suns, P19-B Harden step-backs, P20-B kids from the logo.
- Unlabelled videos, confirmed by the creator 2026-12-12: `set curry journey .mp4` = P14-E (Seth's story), `curry ai luka vid v2.mp4` = P18-C (Butler's Last Dragon post), `Kobe Gives Curry Respect After Draining Long Three.mp4` = a Kobe moment for P23. Still to check by eye on the PC.
- Links for everything still missing are in `shotlist-to-find.md` under "Links found 2026-12-12".
- Exact duplicates (same byte size): the 7 original-name files in "Clips - downloaded" are the same files as P02-C, P03-A, P08-D, P09-B, P19-C, W-06 and W-07. The coded copies are the ones to use.
- More stills checked 2026-12-12: P04-B (2014-15 MVP plaque, team behind him, AP) good; P10-B (hand splint at the Chase Center podium, 2019) good; T-A ("night night", Paris, USA No. 4) good, the best thumbnail; T-B (Curry's ring-finger point on the Boston parquet, 2022 Finals) good; `kobe and curry .avif` (1800x1198, Curry and Kobe smiling postgame at Staples, Kobe in a towel) good for P23 and better than the game-action Kobe photo for the "calmness" beat.

**Next**: on the PC, download the Drive folder as a zip to Downloads, then check every video (resolution, game, jersey, score bug, date) and transcribe the clip-slot quotes by ear (Mark Jackson, Popovich, the witnesses), and adjust the script to the exact words. Voiceover only after that, with the creator's OK.

## Update 2026-12-12, later: footage gathered
- The creator downloaded 30 clips with yt-dlp (highest real resolution, YouTube's AI-upscaled "-sr" versions skipped) and uploaded them all to the shotlist folder. Codes: P02-A, P02-B, P02-B2, P03-D, P03-E, P04-ACD, P04-F, P05-A, P06-A (full OKC game), P08-E, P08-E2, P08-E3, P08-E4, P09-D, P09-D2, P10-A, P12-A, P12-A2, P15-A, P15-A2, P15-B, P17-B, P17-B2, P17-C, P17-C2, P19-A, P19-A2, P19-B, P20-B, P20-B2.
- Resolutions (ffprobe on the PC): 17 are 1080p; 13 are 720p because that is the source's real top quality (2013-2021 uploads).
- P03-A2 (2009 draft fan upload) was 576x324, not used. For the draft: P03-B photo + the vertical NBA Vault clip cropped to 16:9.
- Not downloaded yet: P09-C Durant All The Smoke Ep 14 (link in shotlist).
- Still no video: P03-C picks 1-6, P14-B "superpowers" (X only). Screenshots still to take: P04-E, P09-A, P14-C.
- Download command used (PowerShell, one line per clip): yt-dlp -f "bv*[format_id!*=-sr]+ba/b[format_id!*=-sr]" -S "res,vcodec:h264,ext:mp4:m4a" --merge-output-format mp4 -o "NAME %(height)sp.%(ext)s" URL

## Creator's standing rules
- Real footage fills the screen; graphics only if official-looking or quick, then back to basketball.
- Whatever the narrator says, the screen shows that exact thing, or the closest real thing, so viewers can follow. The line-by-line picks live in `shots.tsv`; `storyboard.md` is built from it.
- Plays run whole under commentary; no auto freezes, jumps or circles.
- Footage is muted under the voice; only clip slots play their own sound.
- Players' real cursing stays in, no bleeps. The narrator stays clean.
- No gags unless they're real and fit. Never AI images or faces of real players. Every quote real and exact.
- Ask before spending ElevenLabs or vidIQ credits. Never commit `elevenlabs-key.txt` or "api key elevenlabs.docx".
- Self-review every clip (frames, jersey, score bug) before handing over; show the plan before big changes.

## Update 2026-12-12, evening: script clip lines
- Creator's rule: the narrator never says a clip's quote. He sets it up or follows it, and the clip speaks. Applied to P2 (Jackson), P4 (Barkley, new CLIP 17), P9 (TechCrunch CLIP 18, KD burner CLIP 19), P14 (Seth CLIP 20), P15 ("It sucks" CLIP 7) and P20 (LeBron tease). P19 Popovich: no video; use the photo `P19-E popovich scoffing` with a 3 s quote card, words checked against `P19-C`.
- Added the Draymond headlock on Gobert (Nov 14, 2023 at Minnesota, 5-game suspension) to P14 as CLIP 21.
- New in Drive: `kd recording .mp4` (P09-C), `kd screenshots.png` (P09-A), `charles barkley 0-1.jpg` (P04-E), `P14 warriorstalk x video 1280p.mp4` (Seth on Greatest of Their Era, Aug 2025, glitchy frames at 0:15-0:21), the headlock clip, `screams-game-official-ray-acosta…webp` (Draymond at a ref, Curry's hand on him), `R.jpg` (2018 Finals G1 scuffle, Draymond and Tristan Thompson).
- P14-C found: `its always love s dot.png`, Draymond's own story (money23green) reposting the Seth clip. Wording confirmed: "It's always love S Dot! You be trying to go at my mans". Optional still: P14-B "superpowers" (X only).
- Next: the creator plays clips 9 and 17-21 once for exact words and in/out seconds, then the script locks.
