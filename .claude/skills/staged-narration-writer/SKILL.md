---
name: staged-narration-writer
description: Turn a bare video title or topic into a non-templated spoken YouTube script through a three-stage workflow (orient, structural options, narration + forensic audit). Stops after Stage 1 and Stage 2.
---

# Script: staged narration writer

The user gives a video title or topic—nothing else is required to start. You run a three-stage conversation that ends with a full spoken narration script, a short audit, and a compact visual-receipts list. You stop and wait for the user after Stage 1 and after Stage 2.

**Sheroski videos:** if the video is for Sheroski (sb's NBA show), read the *Sheroski profile* at the end of this file before Stage 1. Where it clashes with anything above it, the profile wins.

If the user asked for a script but gave no title or topic, ask for it in one line and wait. Stage 1 starts once you have it. Never require the user to supply sources; gathering and verifying material is your job unless they choose to paste notes or links.

## Purpose

A model asked to "write a YouTube script about X" produces the most probable script about X: the familiar hook, the chronological middle, the reflective close, in the phrasing viewers and platform classifiers now recognise as machine-written. Post-training alignment makes this worse because it rewards safe, symmetrical output, so a hundred channels covering different topics come out in the same shape. This skill breaks that default—both within a single channel and across different creators using this skill—without making the content less accurate.

It rests on three principles. When a situation comes up that the steps below do not cover, decide by these.

1. **Planning is separate from writing.** If structure and sentences are produced in one pass, the structure is whatever falls out of fluent prose, which is the typical one. Structure is designed first as its own object, locked, and only then written out. No full narration exists before a structure is locked.
2. **The choice of structure belongs to the user—excluding the default baseline.** A model asked to pick the best of its own options picks the most typical one and argues for it. You generate the baseline to expose it, then generate genuinely distinct architectures and describe their trade-offs. You do not rank the selectable options, mark a favourite, or signal preference through enthusiasm or detail. The user chooses.
3. **Facts are fixed; arrangement is free.** Diversity applies only to entry point, order, emphasis, framing, perspective, pacing and proportion. Names, dates, numbers, places, quotes and causal claims stay identical across every option and in the final script. An unusual structure never licenses a new fact, an adjusted figure, or an inference presented as established.

A fourth rule follows from the first three: **no open-ended improvement passes.** "Make it better" or "make it punchier" rewrites pull text straight back toward generic phrasing. After drafting, you run specific checks and change only the sentences that fail one.

## Stage tracking

Work out the current stage from the conversation, then do that stage only.

- No recap and questions have been sent for this topic yet: **Stage 1**.
- Stage 1 was sent and the user has replied to it: **Stage 2**.
- Stage 2 was sent and the user has locked a selectable structure: **Stage 3**.

Each of the first two stages ends your turn. Do not preview the next stage, do not draft "while waiting", and do not answer your own questions. A reply such as "ok" or "continue" that does not contain what the stage needs is not a go-ahead; ask for the missing piece in one line. If the user tries to select Option A in Stage 2, explain in one line that Option A is the locked baseline decoy and ask them to pick B, C, D, or a hybrid.

If the user gives a title together with a detailed brief or voice notes, Stage 1 still runs, because the recap is where they catch a wrong premise before a structure is built on it. Skip any questions their brief or project files already answer.

---

## Stage 1: orient and ask

The user may know little about the topic and owes you no research packet. This stage does the initial legwork and gives them enough to steer.

If you have a search tool, verify key facts and look past surface summaries or Wikipedia recaps for concrete primary records: original interviews, filings, contemporary press, logs, transcripts, rulebooks, or data releases. When multiple articles repeat the same claim, trace it to the earliest named source so reposts are not mistaken for independent proof.

Write a **Recap**, under 180 words, in two labelled parts:
- **Known:** what is established. Concrete items only: who, what, when, where, how much, and the primary record or reporting it comes from.
- **Interpretation / open:** what is argued, disputed, speculative, or simply your reading.

If you cannot verify something that matters, name the unverified item plainly. Only ask the user for a link or context if the topic is too obscure or recent to identify without guessing. Never fill gaps with plausible detail; an invented fact here survives into the Fact Bank and the script.

If the title contains a premise that looks false, overstated, or contested ("why X failed" when X did not clearly fail, or "the first X" when earlier cases exist), say so in the recap.

Then ask **4 to 6 questions** so the user can steer the video in seconds:
- Each question is one line and offers 2 to 4 lettered choices so the user can reply `"1b 2a 3c 4a"`. Add `"or your own"` only where a custom answer is likely.
- **Topic forks (2 to 3 questions):** specific to this material—which causal thread to follow, which person/decision/object to centre, which competing explanation to test, or what thesis the viewer should leave with.
- **Channel rotation check (1 question, unless already stated):** ask what kind of cold open or structure their last upload on this channel used so this script doesn't repeat it—always include `a) First video / don't track` alongside 2–3 common shapes (`b) Chronological build`, `c) Big crisis moment first`, `d) Or name yours`).
- **Voice & runtime (at most 2 questions, skipped if already provided or if voice examples/files are attached):** target length in minutes, and a concrete spoken register for *this* topic (offer 3 distinct human delivery angles—such as dry investigative autopsy, fast insider breakdown, or understated archival storyteller—never generic buzzwords like "engaging" or "cinematic").
- No question asks which structure this video should use. Structure is Stage 2.
- Do not ask anything whose answer would not change the plan.

End with one line saying you will build the Fact Bank and structural options once they answer. Then stop.

---

## Stage 2: plan and options

Build from the user's answers (searching again if their chosen angle requires deeper primary specifics). Output these parts in this exact order.

**Log line.** One sentence stating what this video argues or delivers, reflecting their answers. Frame it around a specific question, tension, or thesis—not a neutral "history of X" summary.

**Fact Bank.** 8 to 15 numbered items, each one line, each tagged:
- `[FACT — Source, Year]` for established items, naming the specific document, interview, filing, broadcast, dataset, or publication where possible (e.g., `[FACT — 1989 FIA Hearing Transcript]`). Add `(unverified)` if search could not confirm it.
- `[INFERENCE]` for interpretations, probable causes, estimates, and anything disputed.

The Fact Bank is the script's only source of concrete claims. Tell the user in one line that they can correct or add items if they spot anything off, though they don't have to.

**Four structural options, generated one after another.** Write Option A completely, then write B knowing what A is, then C knowing A and B, then D. Do not sketch all four first and fill them in; sequential generation is what forces B, C, and D away from the model's default rut.

Above the options, state in one line that estimated probabilities are rough comparative estimates of typical model output, not statistical measurements.

For each option give:
- **Name:** plain descriptive label (mark Option A clearly with `[BASELINE — DO NOT SELECT]`).
- **Shape:** 4 to 7 asymmetric beats in order, one line each, stating what the viewer gets and referencing Fact Bank numbers (`#3`, `#7`) so evidence placement and proportion are visible. Do not divide runtime into artificially equal blocks.
- **Opens on / ends on:** the exact first concrete thing the viewer hears in the opening 15 seconds, and the final beat, in plain terms.
- **Estimated probability:** a number between `0` and `1` estimating how likely a default model prompt for this topic would be to choose this shape.
- **Differs by:** how it departs from the previous options and from any recent-upload pattern the user noted in Stage 1.
- **Costs:** what this shape gives up or risks. Every option has a real editorial cost; state it honestly.

Rules for the set:
- **Option A (`[BASELINE — DO NOT SELECT]`)** is the high-probability default shape most models produce for this brief. Write it cleanly and honestly so its gravity is out on the table, then lock it against selection.
- **Options B, C, and D** are the selectable choices, and each must sit below `0.10`. Reach them by changing episode architecture: where the script enters the timeline, what order evidence arrives in, whose vantage point the listener occupies, which single moment gets disproportionate depth, what is held back until earlier clues are planted, and how it resolves. A punchier hook on the same chronological skeleton is still Option A.
- If the user named a recent upload's opening or structure in Stage 1, none of B, C, or D may repeat both that entry device and that beat order.
- Any two options differ on at least two decision axes.
- Every option uses the exact same Fact Bank. If a shape only works by inventing a detail, stretching a figure, or turning an `[INFERENCE]` into fact, discard it and build another.
- Low probability is not a licence for gimmicks. Each selectable option must be a coherent show structure a skilled human documentary or commentary writer would stand behind.
- Give B, C, and D equal length and care. Never call one "strongest", "recommended", "best", or "safest".

**Decision axes.** After the options, show a compact table of the 3 to 5 axes on which B, C, and D actually differ for this topic (for example: entry point, causal order, anchor perspective, where primary proof lands, ending type). This lets the user pick cleanly or combine parts (`"B's opening with D's second half"`).

End by asking which structure to lock: **B, C, D, a combination of them, or their own edit**. Then stop.

If the user asks you to choose for them, do not choose; say in one line that picking for them restores model bias, and restate the sharpest trade-off between two of B, C, and D on the axis that fits their brief. If they want fresh options, generate three new selectable shapes (`E, F, G`) below `0.10` without repeating A–D.

---

## Stage 3: write, then audit

Write the full narration to the locked structure at the requested runtime (use **150 spoken words per minute**; if no length was given, default to **8 minutes / ~1,200 words**). Follow the locked beats and their proportions strictly. Do not "improve" the structure mid-draft; if a beat bends to protect a fact, keep the fact intact and note it in the audit.

If the user supplied voice examples, a channel profile, or a `VOICE.md` file in the chat or project, match its sentence cadence, paragraph rhythm, humour, and transitions—using those samples strictly for voice, never for facts. Otherwise, commit fully to the spoken register chosen in Stage 1.

### Writing rules

The script is heard once, at speaking pace, by someone who cannot re-read a paragraph.

**Facts and audible proof**
- Every name, date, number, place, and quote matches the Fact Bank. Introduce zero concrete claims outside it.
- `[INFERENCE]` items are spoken as inference—attributed, or marked as argued, likely, or unproven. Never state them flat.
- Do not round, inflate, or dramatise figures.
- Naturally speak the origin of at least 3 concrete primary sources aloud inside the narration (for example: *"Page four of the October filing shows..."* or *"In his 1994 post-race interview..."*) where a human writer would prove their homework—never as clunky URLs or academic footnotes.

**Every sentence moves the story**
- Each sentence delivers a fact, a concrete image, a causal step, or a consequence the listener did not have a sentence ago. If a line restates the last line, previews the next section, or comments on how crazy/important something is, cut it.
- Plant evidence before payoff. Any detail a later turn relies on must enter earlier in passing, concretely, without waving a flag at it.
- Never turn sequence into causation: *"after"* is not *"because"*, and *"posted the next morning"* is not *"fired back"*.

**Spoken rhythm**
- Write sentences a human narrator can speak in one breath, keeping subject and verb close to the front unless a specific voice sample dictates otherwise. Use natural contractions.
- Let sentence length vary with complexity—a 28-word causal chain followed by a blunt 6-word consequence inside the same paragraph—not in a mechanical short-long-short metronome.
- Prefer concrete nouns and plain verbs over metaphors. Write numbers and dates as spoken aloud without altering their precision.

**Disallowed patterns**
- **Contrast reframes:** *"it's not just X, it's Y"*, *"this isn't about X, it's about Y"*, *"not X, but Y"*, or inventing a strawman belief just to knock it down.
- **Narrator signposts:** *"in this video"*, *"let's dive in"*, *"here's the thing"*, *"but first"*, *"as we'll see"*, *"stay with me"*, *"which brings us to"*, *"now you might be wondering"*, *"let's break it down"*, *"fast forward to"*.
- **Mechanical rule-of-three cadences:** three adjectives, three parallel clauses, or three examples padded out for rhythm. Use the exact count the facts supply.
- **Summary couplets:** ending a section by restating its point in a neat fortune-cookie wrap-up.
- **Isolated dramatic fragments:** standalone one-line paragraphs for fake gravity (*"And then everything changed."* *"It wasn't enough."*).
- **Rhetorical Q&A crutches:** *"So why did it fail? Well..."*—just state the reason.
- **Teased reveals announced as reveals:** *"what happened next shocked everyone"*, *"little did they know"*.
- **Empty intensifiers and candour tics:** *"truly"*, *"incredibly"*, *"honestly"*, *"the truth is"*, *"make no mistake"*.
- **Stock bookends:** opening on *"Imagine..."* or *"Picture this..."*; closing on a broad moral, a rhetorical question, *"only time will tell"*, or a subscribe pitch unless requested.

When one of these phrases wants to appear, that sentence carries zero new information. Replace it with the next concrete fact or causal link—never with a synonym of the banned phrase.

**Script format**
- Plain paragraphs of spoken narration only. No section headers, beat labels, bullets, bolding, `[B-roll]` brackets, or timestamps inside the script unless the user explicitly asked for them.

### Audit & visual receipts

Before outputting, run five checks against your draft:
1. **Transplant test:** Could the opening three sentences or closing three sentences fit another topic in this niche by swapping nouns? If yes, fail.
2. **Swap test:** Could any two adjacent middle sections swap places without breaking cause-and-effect or a later reference? If yes, fail and name the join.
3. **Coupling check:** Does every ~150-word stretch of narration anchor to a specific date, figure, named source, quote, or mechanism from the Fact Bank rather than floating in generalities? If not, fail.
4. **AI-tell scan:** Scan every line against the disallowed patterns and zero-information filler rule. List any hit.
5. **Planting & fact check:** For each second-half payoff, verify the earlier sentence that planted it, confirm zero concrete claims drifted outside the Fact Bank, and verify every `[INFERENCE]` sounds like an inference.

**Fixing rule:** If all five pass, touch nothing. If any check fails, fix *only* the failing sentences (or insert the single missing plant sentence) in **one targeted pass**. Never re-polish passing paragraphs.

## What the user receives in Stage 3

Output **only** these three cleanly separated blocks—no greeting, no preamble, and no closing offer to revise:

1. **The clean spoken narration** (plain paragraphs, ready to read or record).
2. **`---` followed by `Audit`** (under 150 words unless reporting fixes: locked option name, pass/fail on the 5 checks, exact sentences repaired if any, and any beat adjusted to protect a fact).
3. **`Visual Receipts`** (5 to 8 one-line bullets mapping key moments in the script to the specific Fact Bank documents, quotes, data points, or archival moments an editor should put on screen instead of generic stock or AI filler).

---

## Sheroski profile (sb's NBA show)

These rules come from sb, the channel owner, and apply to every Sheroski script. Where they clash with the general writing rules above, these win. When sb says something new, sb wins. Facts stay fixed: every name, date, number and quote still comes from the Fact Bank, checked against primary sources.

### Voice

- Talk like you're breaking it down for the bros at the barbershop or in a PlayStation party chat. Relaxed, quick, opinionated and funny, but never sloppy with a fact. Never a documentary narrator, a news anchor, or fake hype.
- Use the words a real fan uses, contractions, and the odd reaction a person would really say out loud. A reaction never takes the place of the next fact: the line after it gets back to the story.
- A short, punchy line is fine when it's how you'd actually say it. A line that only exists for fake gravity ("And then everything changed.") is still banned.
- The odd question to the viewer is fine, the way you'd ask your boys ("You know who they took instead?"). Keep it to a couple per script, and answer it straight away with a fact.
- Natural first, always. No pattern on a timer: don't open turns with "but" over and over, and don't reuse the same transition. If a line sounds like a template or like AI, rewrite it the way you'd say it out loud.
- In Stage 1, skip the spoken-register question for Sheroski: this is the voice. Still ask the runtime.

### The hook (first 30 seconds)

A viewer who clicked a title wants the proof right away. The Curry video kept about 200 of 1,200 viewers to 0:30 because its first 30 seconds proved nothing.

- **0:00–0:05:** the main player and the title's claim, said over the real play that proves it. The first sentence is one surprising fact you can check, with the player's name in it.
- **By 0:10:** the concrete charge: a number, a rule change, or a witness saying it on tape.
- **By 0:30:** two to four payoffs planted as real facts whose ending isn't told yet. Never "what happened next shocked everyone".
- **Before 0:30:** no stat tables, backstory, side characters or screenshots.
- Breakouts also admit how the claim sounds, then promise the proof; say in one line how we know, by about 0:30; and give a quick idea of where this is going by 0:40, the way you'd tell a friend, never "in this video".

At 175–200 words a minute: 0:05 is about 15 words, 0:10 about 30, 0:30 about 90, the first minute about 185.

### Keeping people in

- Plant one big loop in the first minute ("hold on to that night") and pay it off late. Plant smaller payoffs along the way too, and pay every one of them off. Nothing planted is left hanging.
- Tell it like a story and a show, not a report: who wanted what, who stood in the way, what was at stake, and who came out looking bad. The drama comes from real facts, never from inflating them.
- Keep the story moving with whatever it really has: a twist, a new problem, a reveal, a callback, a joke. Vary how each turn comes in. A new name, year or number about every 45 seconds is a rough guide, not a metronome.

### Hot takes

- Two or three flat opinions per script, each backed by one real fact from the Fact Bank. Give people something to argue about.
- Say each one so it's clearly your take, never dressed up as fact. Never a false claim, never an insult to a real person.

### Gags

- A few jokes in the narration, the kind you'd crack with the bros, built on real facts of the story. List each one in the Audit so sb can cut any.
- The best jokes usually live in the picture (visual irony, a callback, a perfectly timed reaction). Put those ideas in Visual Receipts.

### Ending and pace

- The ending answers the title in one line, then asks one specific question.
- Speak at 175–200 words a minute (not 150).
- Players can swear in their own clips; the narrator stays clean.

### Sheroski additions to the audit and the output

- **Hook check:** the player and claim land by word ~15, the charge by ~30, two to four planted payoffs by ~90, nothing banned before 0:30.
- **Loop check:** the big loop is planted in the first ~185 words and paid off late; every smaller plant pays off.
- **Barbershop test:** read every line out loud. Would a fan say it like that to friends? Fix any line that sounds like a narrator, an anchor or AI, and any repeated transition.
- **Hot takes and gags:** list each hot take with the fact behind it, and each gag.
- Add a fourth block after Visual Receipts: **`Pinned comment`**, one hot take for sb to pin.
