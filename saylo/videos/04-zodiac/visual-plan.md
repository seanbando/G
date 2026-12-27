# 04 Zodiac: visual plan (Yesterday method, no Blender)

Based on `saylo/channel/yesterday-visual-analysis.md`. The target mix for this video:

| Type | Share | What it is here |
|---|---|---|
| Real documents and photos, with push-in or 2.5D parallax | ~55% | The letters, all four ciphers, the car door photo, the SFPD wanted poster and composite, Fouke's memo, the FBI 2020 statement, the solvers' 2024 paper, newspaper front pages (a few seconds each), Allen's photo (news photo, short), FBI Vault pages |
| AI stills in one locked style, with parallax | ~25% | Scenes with no photo: the parking lots at night, the hooded figure at Berryessa (faceless, back or silhouette), a cab on Washington Street, three newsrooms opening mail, a kitchen table with a cipher, a pay phone, Highway 132 at night |
| Signature graphics (built by Claude in the cloud, Python + ffmpeg) | ~15% | See below |
| Short real clips | ~5% | KGO 1969 broadcast (a few seconds), Bay Area 1969 archival, 2020 news of the solve. Each under 7 s, on the exact line, with logos cropped |
| 3D | 0% | None needed |

## The three signature graphics (our "family tree")

These recur and build across the video, the way the Habsburg tree gains skulls:

1. **The cipher board.** The 340 grid on dark teal paper.
   - Open: symbols shuffle (Blake's 650,000 arrangements) and the counter spins.
   - Mid-video: it sits there, unread.
   - About 75% in: the diagonal reading path draws itself in amber, the shifted symbol flashes, and the plaintext types on line by line.
   - Close: the 13-symbol "My name is" cipher, alone, never solved.
2. **The mailbag.** A dark board where every envelope lands as it arrives, each with its postmark date typed on. July 31 ×3, Aug, Oct 13 (shirt), Nov 8 (340), Nov 9 (bus bomb), Dec 20 (Belli), Apr 1970, Jun 1970, Jul 1970, Jan 1974. Cut back to it at every new letter, so the board fills up over the video. It's the spine of the D structure.
3. **The Bay Area map.** A dark map, four amber pins that drop as each attack happens, and a route line for the Stine cab (Mason & Geary → Washington & Cherry), plus the patrol car's approach. Later the theories act adds Riverside far to the south.

Extra for the theories act: **the verdict card.** Each theory's name types on, the evidence appears as three or four lines, then a stamp lands: "UNPROVEN", "DOESN'T HOLD", "OPEN". That's Yesterday's "test it, then verdict" made visual.

## The locked AI style (paste the same suffix into every image prompt)

> 1969 San Francisco, painted editorial illustration, visible brush texture, limited palette of deep teal and warm amber, soft film grain, faces turned away or in shadow, no text, no signs, 16:9

(Updated Dec 27: the style is clearly painted, never photoreal, so it never pretends to be a real photo. See "Why his AI reads as clean" in `channel/yesterday-visual-analysis.md`. No AI video clips: stills plus parallax only.)

Rules:
- No real person's face. People are seen from behind, in silhouette, or as hands.
- Never show the killing itself. Show the place, the car or the object the record names.
- Generate 2–3 per scene and pick one. Consistency matters more than detail.

## Motion: how to make every still move (cloud or CapCut)

- **2.5D parallax:**
  - In CapCut, "3D Zoom" (Photo animation) on each still.
  - Or Immersity AI / LeiaPix.
  - Or Claude in the cloud: depth-map parallax with Python and ffmpeg. This can be tested on one image first.
- **Push-ins:** 4–8% scale over the shot, slow. Macro zooms on the line the narration names: "by knife" on the car door, the date on the memo, "Me-37 SFPD-0".
- **Grade everything** with one LUT/adjustment: teal shadows, amber highlights, grain, vignette.

## Pace

- Hook (first 60 s): 3–4 s per shot.
- Body: 5–8 s per shot. Documents and the cipher board can hold 8–12 s while the narration reads from them.
- About 30 min means roughly 280–330 shots. Most are stills with motion, so they're cheap.

## Who makes what

| Item | Who | Tool |
|---|---|---|
| Cipher board, mailbag, map, verdict cards, typed dates and name tags | Claude, in the cloud | Python + ffmpeg (`make_card.py`, new graphics scripts) |
| Document scans (FBI Vault, letter images) | Claude finds and lists them; creator downloads where blocked | `footage.md` with links |
| AI stills (about 40) | Creator | Any image generator, with the locked style suffix |
| Parallax on stills | Creator (CapCut 3D Zoom) or Claude (depth parallax test) | — |
| Assembly on word timings | Claude | `assemble.py` + `vo-words.json` once the voiceover exists |

## Next steps

1. The voiceover gets recorded first (VOICEOVER GATE), so every shot is cut on word timings.
2. Claude builds the three signature graphics as test clips for approval.
3. Claude writes `shot-list.md`: one row per line, with visual, source, motion and the AI prompt where needed.

## Filling 30 minutes: full shot budget (added after the cipher board test)

About 300 shots. The cipher board is one of ~45 graphic shots. The rest:

| Source | Shots | Screen time | What, specifically |
|---|---|---|---|
| Real documents and photos (push-in, parallax, macro zoom) | ~110 | ~11 min | Every letter (FBI Vault + archive scans), the 4 ciphers, the car door, the SFPD wanted poster and composite, the Fouke memo, Chronicle front pages, victim photos (plain, respectful), Allen, Toschi and Armstrong, Belli, the solvers (Virginia Tech article), the 2024 paper figures, the FBI statements, Riverside / Bates, the Graysmith and Stewart book covers. Each item gets 2–4 different crops across the video |
| 1969–70 Bay Area TV archive | ~35 | ~3.5 min | The SFSU Bay Area Television Archive (diva.sfsu.edu) holds KPIX/KRON/KGO Zodiac reels: a 1969 compilation reel, the KGO Dunbar footage, Hartnell interviewed outside KGO, Toschi interviews, Paul Avery on Bates. Clips under 7 s, set up and broken down (fair-use commentary). Check each clip's rights notes |
| Signature graphics (cipher board, mailbag, Bay Area map, verdict cards, timeline bar, typed dates) | ~45 | ~5 min | Built by Claude in the cloud |
| Google Earth Studio flyovers of the real places | ~20 | ~2 min | Lake Herman Road, Blue Rock Springs, Lake Berryessa, Washington & Cherry, Mason & Geary, Highway 132, Riverside City College, the Chronicle building. Free for YouTube with the "Google Earth" credit on screen |
| AI stills in the locked style, with parallax | ~60 | ~5.5 min | The 1969 night scenes with no photo |
| ~~Desk footage filmed by the creator~~ (dropped: creator won't film) | ~30 | ~3 min | Phone on a tripod, top-down or 45°, one desk lamp. Hands only: printed copies of the letters and ciphers, a magnifier over "by knife", a pen tracing the diagonal path on a printed 340, envelopes laid out by date, an index card per theory flipped over at each verdict. This is real footage of a person, without a face |

Total ≈ 30 min. No Blender, and no paid video generation required.

**On a presenter:** in the Habsburg video the host was about 15% of screen time, mostly short bridges (intro, sponsor, "let's find out why"). If the creator goes on camera, those bridges replace about half the desk footage. If not, the hands-on-desk shots do the same job: a human presence between acts.

## No-filming replacement for the desk footage (creator can't film)

The ~3 min of desk shots is split into three sources, with nothing filmed by the creator:

| Source | Shots | Time | Who |
|---|---|---|---|
| **Digital case desk** (built by Claude): one dark desk background with a lamp pool; real document scans slide in, stack and fan out; a magnifier ring moves over the key line; an amber pen line traces paths; theory cards flip to verdict stamps | ~18 | ~1.8 min | Claude, Python + ffmpeg, same engine as the cipher board |
| **Free stock** (Pexels / Pixabay, free for YouTube, no credit needed): a typewriter close-up, envelopes, a rotary phone, rain on a windshield at night, a 1960s-style radio, a reel-to-reel tape | ~8 | ~0.7 min | Creator downloads from a list of search terms Claude writes |
| **Public-domain 1960s footage** (Prelinger Archives on archive.org): San Francisco streets, cabs, a newsroom, printing presses | ~6 | ~0.5 min | Creator downloads from a list Claude writes (archive.org is blocked from the cloud) |

The presenter bridges between acts become **chapter cards on the mailbag board** (the next envelope lands, and its date and chapter name type on), so the board itself is the recurring "host."
