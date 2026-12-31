# Sheroski playbook: how a long-form video gets made

This is the method from the Harden episode ("The Greatest Con Artist in NBA History?", Dec 2026), built on the Curry episode ("The Man Who Made Basketball Unfair"). Use it for every Sheroski long-form video, trial or not. The staged narration writer's three stages still run (orient → options → write); this adds the Sheroski layer on top.

## The core rules (never skip)

1. **Say it, then the clip proves it.** Every claim the narrator makes is followed by footage, a witness on tape, a freeze-frame or a graphic that proves it. If nothing can prove a line, cut the line.
2. **The narrator never says the clip's words.** He sets up the clip ("then reporters put the question to Harden himself") and stops talking. The clip delivers the line.
3. **Witnesses tell the story.** Real people on tape (players, coaches, podcast hosts, broadcasters, the player himself) carry the jokes and the emotion. The narrator stays dry and quick.
4. **One moment per paragraph.** About 70–130 words, one scene, 1–3 numbers. Never stack 4–6 facts in one paragraph, and never jump through the timeline several times in a row.
5. **Both sides in every chapter.** Every accusation gets its answer in the same chapter, often in the same scene. Fans of the player must hear their side argued properly, including his best moments (awards, records, sacrifices, big games).
6. **Open loops, paid off.** The hook gives a little: concrete facts left unexplained. Each is paid off later. Never give away the whole video before the logo.
7. **Facts are fixed.** Every name, date, number and quote matches the Fact Bank. Opinions are attributed. Allegations are labelled as allegations. Rumours about someone's private intentions stay out.
8. **Quotes keep their context.** Never cut a clip so it sounds like an admission it wasn't (Harden's "for sure" stays attached to "I just ask officials to call what they see").
9. **Check the math.** If a stat sounds dramatic, test what it actually means (Harden's 32% drop in three-shot fouls = 0.42 points a game over 7 games). Saying so out loud makes viewers trust the video more.
10. **The channel hook rules apply** (see "Channel rule: Sheroski" in SKILL.md): name + promise word in the first two sentences, a number or witness by about word 45, 2+ planted payoffs by about word 95, logo by about word 125.

## The workflow, step by step

### 1. Research and verify
- Search for the facts and trace each to its earliest named source (box scores, NBA.com, team releases, original interviews, the reporter who broke it).
- **Recency check:** the date is whatever today is. Re-check every "career" number and record against the latest season and playoffs (Harden's Game 7 record changed after the 2026 playoffs; a source from 2025 was out of date).
- Mark anything unconfirmed as unverified. Never fill a gap with a plausible detail.

### 2. Title and competition check
- Search YouTube (vidIQ `vidiq_youtube_search`) for the title and the angle. If the angle is crowded (Harden "biggest choker" had three recent videos), pick a fresh one ("con artist" had none).
- Title: one promise word the video can actually test ("unfair", "con artist"). Add "?" when it's an accusation.
- Thumbnail: one word plus "?" ("FRAUD?"), player in jersey so it reads as basketball.

### 3. Angle
- One central question the viewer thinks they already know the answer to, so the video can make them doubt it.
- For trial videos: list the charges, each with a different "victim" (Harden: referees, defenders, franchises, himself).

### 4. Fact Bank and Clip Bank
- **Fact Bank:** numbered facts tagged `[FACT — source, year]` or `[INFERENCE]`.
- **Clip Bank:** real moments that prove lines, each marked ✅ confirmed or ⚠️ headline only. Where to look:
  - Press conferences and postgame interviews (the player, teammates, coaches, opposing coaches).
  - Podcasts: All The Smoke, Gil's Arena, Club 520, Nightcap, The Old Man & the Three, Pat Bev Pod, Mind the Game, Draymond's show.
  - TV: First Take, SportsCenter, Inside the NBA, the original broadcast calls.
  - Social posts: real screenshots of tweets and Instagram posts, never recreations.
  - Viral fan moments (the Drew League heckler) and odd reported details (the hotel ballroom walk-throughs).
- Look for **contradictory evidence from the same game or series** (45 and 42 in the same Boston series as 0 fourth-quarter points). These make the best courtroom scenes.
- Look for **the player's own words** about the charge (Harden's regret about "giving up on being James Harden").

### 5. Structure
- Trial episodes: see `sheroski-trial-format.md`.
- Non-trial episodes: same toolkit, different frame (see the end of `sheroski-trial-format.md`).
- Vary each chapter's device (witnesses, instant replay, receipts, film room, rapid back-and-forth) so no two chapters feel the same.

### 6. Write
- Use the clip-slot format in `sheroski-script-format.md`.
- Voice: hype commentator, party chat, short punchy lines, dry jokes. Comedy comes from witnesses and visual gags, not narrator one-liners.
- Courtroom beats in one narrator's voice: "Objection." / "Sustained." / "Do the math." Use them to interrupt, not to summarize ("The prosecution says… The defense says…" over and over reads like a transcript).

### 7. Balance pass
- Tally prosecution vs defense beats per chapter. If a chapter or the ending leans one way, add the strongest missing evidence for the other side.
- Put the player's full résumé (awards, all-time ranks) as the defense's closing argument before the verdict.

### 8. Fact and logic audit
- Every number traced to the Fact Bank.
- Sequence is not causation ("after" ≠ "because").
- Small samples stated as small samples.
- A stat that doesn't test the claim isn't used as if it does (Toronto free throws ≠ three-shot-foul study).
- Allegations attributed and labelled ("Harden's account, never proven").

### 9. Risk audit (reputation and defamation)
- Frame the trial as a dramatized mock trial about basketball.
- Accusation words ("con", "fraud") refer to basketball play and public perception, never real crimes or money.
- Avoid wording that implies financial or contract deception ("read the fine print" → "read the scouting report").
- No rumours about private intentions (cut the "gained weight on purpose" theory).
- No repeating speculation about other people's rule-breaking (cut the "side promise" line about Morey).
- Real screenshots only; quote cards carry a source line; stylized graphics labelled so they can't pass for real documents.
- Paste the description disclaimer (template in `sheroski-script-format.md`).
- Keep a source log for every claim that could hurt someone.
- Separate practical risk: copyright claims on clips. Keep clips short with commentary around them.

### 10. Edit
- Give the edit chat the script, the shot list, the voiceover cue sheet and `sheroski-edit-style.md`.

### 11. Deliver and log
- Save the script to `scripts/<slug>.md` in this repo, commit and push.
- Send the file to the creator.
- After the creator's feedback and after the video's retention data comes in, add what was learned to `sheroski-lessons.md`.
