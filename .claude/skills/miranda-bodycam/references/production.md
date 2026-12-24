# Local production manual

## Ingest
Use a new case directory. Keep originals read-only, with working subfolders research, logs, proxies, vo, art, renders. Check actual tool availability first. With Python 3, FFmpeg and ffprobe on PATH, run the bundled script by its path relative to this skill. Quote paths containing spaces.

    python scripts/assemble.py probe "case/raw"

Save the JSON output in the project. Record sources.csv with ID, relative path, agency, record date, camera or role, runtime, time base, audio layout, clock basis, access restrictions, redactions and gaps. For written sources include URL/file, page, date and exact claim supported. Prefer original releases, court records and official findings. Log conflicts instead of quietly choosing a version.

Transcribe locally when available. Work in manageable chunks with overlap, restore original elapsed offsets, deduplicate and check names, numbers, negations and speaker changes by ear. Label inaudible audio. Inspect contact sheets to locate events, then watch full-speed relevant spans plus surrounding context. Check silent pre-event buffers and missing segments. Preserve agency redactions. Never infer dialogue from lips. Never treat a thumbnail grid as complete video review.

Sync on shared sounds or visible events, checking a second anchor near the end for drift. For each segment record event time = source elapsed + measured offset with uncertainty, camera and anchor. Split and remeasure across gaps. Mark unknown order when uncertainty overlaps. Do not fabricate precise clocks. Save timeline.csv with event, source ID, elapsed in/out, event time or range, person, knowledge change, supporting record and confidence.
Save selects.csv with source ID, in/out seconds, exact first/last words or action, purpose, necessary context, covered dialogue, alternate angle, privacy flags and rejection reason for close alternatives. Keep handles outside used ranges.

## Narration and audio
Build a scratch timing pass on paper before generating speech. In cues.csv use cue ID, program in/out, source citation, preceding/following sound, spoken copy, pronunciation, delivery and measured duration. Start around 145 words/minute for planning. A six-second gap with one second reserved fits about twelve words. Shorten a line before changing the voice speed. Keep a breath between narrator and key dialogue.
Use one authorized narrator. Direct the read like explaining evidence across a desk. Underplay strange stories. Slow down on a disputed number. Avoid a trailer voice and impersonation. Make separate numbered takes for difficult lines, measure actual durations, and check pronunciations against sources. If speech generation is unavailable, deliver the cue sheet and clean copy and reserve gaps. Never synthesize witness, officer, dispatch or crime sounds. Default to natural location sound without score.

Use one primary synchronized audio track across angle changes where possible. Remove duplicate mic echoes. Use short audio fades at harmless seams, never clipping the start of commands. Use a J-cut for a genuine incoming cue or an L-cut to finish a thought over its matching visual. Do not make separate moments sound simultaneous. Reduce noise conservatively and compare with raw. Duck only expendable ambience beneath VO. Check mono, headphones and phone playback, intelligibility and peaks.

## Visual decisions
Start with hard cuts on changes in attention or information. Match action across synced cameras. Name a new camera only when perspective matters. Use elapsed-time text for consequential omissions. Avoid stock sirens, fake HUDs, meme sounds, glitch transitions, dashboard cards and animated text repeating narration.

For each intervention log program in/out, exact confusion, source, visual treatment and exit cue in graphics.csv. If the confusion cannot be named, remove the graphic.
- Geography: sketch verified positions first. Use an original simplified overhead diagram or licensed map with attribution. Keep orientation fixed and label time, two landmarks and the relevant units. Reveal the last confirmed point, then advance a solid line only along a documented path. Unknown segment? End the line, show “Contact lost” and resume at the next confirmed point. Never interpolate a street path. Label schematic views “Not to scale.” Conceal private addresses. Exit on the real camera view of the matched landmark.
- Interior or obstructed view: prefer a two-angle sequence. If still unclear, make a simple verified doorway diagram. Never place a person behind a wall on speculation.
- Detail: play once at speed. If a viewer could reasonably miss a material detail, label a single replay or freeze, anchor a restrained outline beside it and return to real time. Never sharpen uncertain evidence into a claim.
- Text: use a consistent sober sans serif, white on a local dark scrim, one amber accent for attention, and labels as well as color. Protect faces, hands, timestamps and subtitles. Test readability on a phone. Show the source and date on a document excerpt, highlight one exact clause, preserve qualifiers. Use two-line captions with speaker attribution where needed. Never reveal an answer in captions early.

## Assembly
Write cut.csv in the case folder with this exact header. Use relative paths. Times are seconds from each source start. Each row appends a synchronized video/audio selection. Optional VO is a separate file with offset measured from that row's start. Use only verified speech-free gaps. Optional art is a transparent full-frame 1280×720 PNG for that row. Split rows to control its duration. Leave optional fields empty as shown.

    source,start,end,vo,offset,art
    raw/A.mp4,10,16,,,
    raw/B.mp4,25,33,vo/001.wav,0.5,art/unit.png

    python scripts/assemble.py check "case/cut.csv"
    python scripts/assemble.py render "case/cut.csv" "case/renders/review.mp4"

Example paths and times are illustrative. The helper creates a private 720p30 proxy with hard cuts, optional art and VO. It uses the first audio stream. It does not redact, transcribe, guarantee sync, duck audio, or produce a master. Allow for frame rounding. For complex edits create a separate FFmpeg filtergraph or native editor timeline using originals, with separate synced dialogue, radio, VO, captions and graphics tracks. Keep all censor masks above reframes. Use original resolution and appropriate frame cadence. Check exported media against the source.

## QA
Review once for story with no notes. At each handoff can someone tell where we are, whose camera this is, what changed and why it matters? Then audit every clip against surrounding tape, every spoken claim against sources, every quote against audio, all clocks and all changes after the initial report. Verify the payoff. Review silent for graphics and audio-only for confusion.
Inspect all frames around mask edges, motion, reflections, cuts, zooms and replays. Check faces of minors and bystanders, private homes, ID screens, plates, medical details, graphic harm, radio addresses, captions and filenames. Remove unnecessary exposure visually and audibly. If a mask fails, trim or cover the shot. Review the full export for sync drift, missing frames, clipped words, peaks, black frames, caption errors and unreadable inserts. Log every unchecked item and keep the file private until resolved.
