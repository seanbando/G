# Harden: voice changes, one batch (nothing recorded until sb says yes)

Rules: whole paragraphs, one take, no glued-in words (sb, 2026-12-31: "you might have to do certain paragraphs again so it won't sound weird").
Same recipe as the original take: eleven_v4, Alex (yl2ZDV1MzN4HbQJbMihG), seed 3031, stability .5, similarity .8, numbers spelled out.
Price: about 0.442 credits per character (the original take: 7,242 credits for 16,378 characters).

| # | Paragraph | Why | New text (what gets read) | Chars |
|---|---|---|---|---|
| 1 | P6, Charge 1 (the fine) | SI dates: warning Nov 7, fine Nov 11, so "a week later" is wrong | The league had noticed long before that. In November twenty thirteen, Harden got a flopping warning, and days later he was fined five thousand dollars, the first player fined for flopping that season. He said he'd appeal. | 221 |
| 2 | P9 + P10, Charge 1 (Harden Rule), read as one paragraph | CLIP 5 (Nash) doesn't exist, so the "his own coach stepped up to a microphone" line is gone and the next line must not start with "Then" | In August twenty twenty-one, the league told referees to stop rewarding what it called non-basketball moves: the leans and hooks and flails designed to draw contact. Reporters nicknamed it the Harden Rule. A few games into that season, reporters put the question to Harden himself. | 281 |
| 3 | P21, Charge 2 (Smart), whole paragraph | the only footage shows an airball in the same possession, not a later shimmy three | Some defenders tried to beat him at his own game. Opening night, twenty twenty-two, Philly in Boston. Harden drives, Marcus Smart slides backwards hunting a charge, and Harden simply stops. Smart crashes to the floor and keeps sliding toward the paint while Harden stands there holding the ball. Two of the league's best actors, one possession. Then Harden put up an airball, so nobody won the scene. | 400 |
| 4 | new paragraph after P25 (end of Charge 2, about 40% in) | sb's subscribe spot: one clean shot, SUBSCRIBE lands on the word | If you're still on this jury, subscribe. There are two charges left. | 68 |
| 5 | P26, Charge 3 opener, whole paragraph | five teams traded for him counting Houston; "that" makes it the Houston version (the four after Houston). Also reads the old NBA.com line out cleanly instead of the cut we made | Four different franchises traded for that James Harden, and apparently none of them read the scouting report. It starts with Harden trying to leave Houston. In December twenty twenty, he reported late to training camp. What is on tape is January twelfth, twenty twenty-one, after a loss to the Lakers. | 301 |

| 6 | Charge 4, Lil B paragraph | his "lift the curse" post came hours after the curse post (both May 28, 2015), not days | ...Then, a rapper named Lil B went online and announced the turnovers were his Based God curse. Hours later, he offered to lift it. (read with the whole 2015 paragraph) | ~420 |
| 7 | Charge 4, Denver film-room paragraph | the score bug: Clippers down 5 with 3:18 left in the second (not "down 6, midway"); Westbrook's free throws made it a 7-point game (not 8) | Denver. Game seven, twenty twenty-five, late in the second quarter with the Clippers down five. ... A play that could have made it a one-possession game turned into a seven-point game. (whole paragraph) | ~900 |

Total so far: about 2,590 characters, about 1,150 credits.
Free cuts already made in the picture (no recording): the Nash and Beverley setup lines (no video exists), Arenas's "$150 million" line with CLIP 26, the hotel-ballroom story and its callback (no real footage).
Charge 4 gets the same check against its clips and on-screen dates; any line it needs joins this batch before anything is recorded.
After recording: every new paragraph is checked word by word (hear_vo.py), cleaned (clean_par.py) and levelled like the rest, then every clip and hold joint is checked so no word gets clipped.
