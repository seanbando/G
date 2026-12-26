"""Sheroski voiceover: two takes per line, keep the tighter/louder one, trim, join.

Usage (from the repo root):
    python sheroski/tools/generate_vo.py sheroski/videos/NN-slug                 # all lines
    python sheroski/tools/generate_vo.py sheroski/videos/NN-slug --only 2,27,94  # test lines
    python sheroski/tools/generate_vo.py sheroski/videos/NN-slug --redo 12,47    # regenerate both takes
    python sheroski/tools/generate_vo.py sheroski/videos/NN-slug --build-only
    python sheroski/tools/generate_vo.py sheroski/videos/NN-slug --takes a      # one take per line

Reads <video>/voiceover-tts.md (lines "L001. text", grouped under "## P1" headings).
Writes:
    <video>/vo/L001-a.mp3, L001-b.mp3   both takes (different seeds)
    <video>/vo/picks.tsv                which take won and why
    <video>/voiceover-full.mp3          joined track, mastered to -16 LUFS
    <video>/vo-timings.tsv              line, paragraph, start, end, text
    <video>/vo-check.md                 report: picks, outliers to listen to

Picking rule (the creator's "generation 2" preference): fewer seconds of internal pause wins;
if close, the louder take wins. A take whose pace is far below the line's other take
(stretched or dragged words) loses.
Key: read from elevenlabs-key.txt at the repo root; never printed.
"""
import concurrent.futures as cf
import json
import os
import re
import shutil
import statistics as st
import subprocess
import sys
import time
import wave

import numpy as np

VOICE_ID = "yl2ZDV1MzN4HbQJbMihG"  # Alex - Upbeat, Energetic and Clear (creator's pick, 2026-12-03)
MODEL = "eleven_v4"
SETTINGS = dict(stability=0.5, similarity_boost=0.8, use_speaker_boost=True)  # creator's s50 / sim80
SEEDS = {"a": 3031, "b": 3032}
API = "https://api.elevenlabs.io/v1/text-to-speech/{}?output_format=mp3_44100_128"

GAP_LINE = 0.14       # between lines inside a paragraph (each line also keeps ~0.12 s of its own lead-in/tail)
GAP_PARAGRAPH = 0.34  # between paragraphs
PAUSE_LONGEST = 0.25  # a pause inside a line longer than this...
PAUSE_KEEP = 0.2      # ...is cut down to this
QUIET_DB = -40

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def key():
    path = os.path.join(ROOT, "elevenlabs-key.txt")
    if not os.path.exists(path):  # cloud session: the proxy adds the real key
        return "proxy-injected"
    return re.sub(r"\s+", "", open(path).read())  # file has a stray space


def load_lines(video):
    lines, para = [], None
    for raw in open(os.path.join(video, "voiceover-tts.md"), encoding="utf-8"):
        m = re.match(r"## (P\d+)", raw)
        if m:
            para = m.group(1)
            continue
        m = re.match(r"L(\d{3})\. (.+)", raw.strip())
        if m:
            lines.append({"id": m.group(1), "para": para, "text": m.group(2)})
    return lines


def generate(line, prev_t, next_t, take, path, k):
    body = {"text": line["text"], "model_id": MODEL, "voice_settings": SETTINGS, "seed": SEEDS[take]}
    if prev_t:
        body["previous_text"] = prev_t
    if next_t:
        body["next_text"] = next_t
    for attempt in range(4):
        r = subprocess.run(["curl", "-sS", "-o", path, "-w", "%{http_code}", "-X", "POST", API.format(VOICE_ID),
                            "-H", f"xi-api-key: {k}", "-H", "Content-Type: application/json",
                            "--data-binary", "@-"], input=json.dumps(body), capture_output=True, text=True)
        if r.stdout == "200":
            return f"{line['id']}-{take}", "ok"
        err = open(path, errors="ignore").read()[:200] if os.path.exists(path) else r.stderr
        if os.path.exists(path):
            os.remove(path)
        if attempt == 3:
            return f"{line['id']}-{take}", f"FAILED {r.stdout} {err}"
        time.sleep(2 ** (attempt + 1))


def ff(*args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], capture_output=True, text=True)


def to_trimmed_wav(mp3, wav):
    # Keep a short lead-in and tail so soft first and last sounds aren't chopped,
    # then fade each edge so no line starts or stops with a hard cut.
    trim = ("silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.04,afade=t=in:d=0.012,areverse,"
            "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,afade=t=in:d=0.02,areverse")
    ff("-i", mp3, "-af", trim, "-ar", "44100", "-ac", "1", wav)


LEVEL_MAX = 4.0  # dB a line may be moved toward the median speech level


def speech_level(x):
    a = x.astype(np.float32) / 32768
    hop = 441
    n = len(a) // hop
    if n == 0:
        return -60.0
    e = 20 * np.log10(np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    e = e[e > -40]
    return float(np.mean(e)) if len(e) else -60.0


def level_lines(wavs):
    """Even out line-to-line volume jumps: move each line toward the median, at most LEVEL_MAX dB."""
    lv = {w: speech_level(read_wav(w)[1]) for w in wavs}
    med = float(np.median(list(lv.values())))
    for w, l in lv.items():
        g = max(-LEVEL_MAX, min(LEVEL_MAX, med - l))
        if abs(g) > 0.5:
            sr, x = read_wav(w)
            write_wav(w, sr, np.clip(x.astype(np.float32) * 10 ** (g / 20), -32768, 32767).astype(np.int16))


def read_wav(path):
    w = wave.open(path)
    sr, n = w.getframerate(), w.getnframes()
    x = np.frombuffer(w.readframes(n), dtype=np.int16)
    w.close()
    return sr, x


def write_wav(path, sr, x):
    w = wave.open(path, "wb")
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(sr)
    w.writeframes(x.tobytes())
    w.close()


def quiet_runs(sr, x):
    hop = sr // 100
    frames = len(x) // hop
    if frames == 0:
        return hop, []
    rms = np.sqrt(np.mean((x[:frames * hop].astype(np.float32) / 32768).reshape(frames, hop) ** 2, axis=1))
    quiet = 20 * np.log10(rms + 1e-9) < QUIET_DB
    runs, i = [], 0
    while i < frames:
        if quiet[i]:
            j = i
            while j < frames and quiet[j]:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    return hop, runs


def measure(wav, words):
    sr, x = read_wav(wav)
    hop, runs = quiet_runs(sr, x)
    pause = sum((j - i) / 100 for i, j in runs if (j - i) / 100 > 0.15)
    longest = max([(j - i) / 100 for i, j in runs] or [0])
    d = len(x) / sr
    rms = np.sqrt(np.mean((x.astype(np.float32) / 32768) ** 2)) if len(x) else 1e-9
    return dict(dur=d, pause=pause, longest=longest, loud=20 * np.log10(rms + 1e-9),
                wpm=words / d * 60 if d else 0)


def tighten(wav):
    sr, x = read_wav(wav)
    hop, runs = quiet_runs(sr, x)
    keep = np.ones(len(x), bool)
    for i, j in runs:
        secs = (j - i) / 100
        if secs > PAUSE_LONGEST:
            start = i * hop + int(PAUSE_KEEP / 2 * sr)
            keep[start:start + int((secs - PAUSE_KEEP) * sr)] = False
    if not keep.all():
        write_wav(wav, sr, x[keep])


def pick(ma, mb):
    """Return ('a'|'b', reason)."""
    for t, m, o in (("a", ma, mb), ("b", mb, ma)):
        if m["wpm"] < 0.85 * o["wpm"]:
            other = "b" if t == "a" else "a"
            return other, f"take {t} drags ({m['wpm']:.0f} vs {o['wpm']:.0f} wpm)"
    if abs(ma["pause"] - mb["pause"]) > 0.15:
        t = "a" if ma["pause"] < mb["pause"] else "b"
        return t, f"less dead air ({min(ma['pause'], mb['pause']):.2f}s vs {max(ma['pause'], mb['pause']):.2f}s)"
    t = "a" if ma["loud"] >= mb["loud"] else "b"
    return t, f"louder ({max(ma['loud'], mb['loud']):.1f} vs {min(ma['loud'], mb['loud']):.1f} dB)"


def mmss(s):
    return f"{int(s // 60)}:{s % 60:05.2f}"


CLIP_LEAD = 0.3  # breath before a clip starts


def load_clips(video):
    path = os.path.join(video, "clip-slots.json")
    if not os.path.exists(path):
        return {}
    return {k: v for k, v in json.load(open(path, encoding="utf-8")).items() if not k.startswith("_")}


def build(video, lines, clips=None):
    clips = clips or {}
    vo = os.path.join(video, "vo")
    tmp = os.path.join(vo, "_tmp")
    os.makedirs(tmp, exist_ok=True)
    listing, rows, picks, stats, t, prev_para = [], [], [], [], 0.0, None
    for ln in lines:
        words = len(ln["text"].split())
        m = {}
        for take in [t for t in "ab" if os.path.exists(os.path.join(vo, f"L{ln['id']}-{t}.mp3"))]:
            wav = os.path.join(tmp, f"{ln['id']}-{take}.wav")
            to_trimmed_wav(os.path.join(vo, f"L{ln['id']}-{take}.mp3"), wav)
            m[take] = measure(wav, words)
        win, why = pick(m["a"], m["b"]) if len(m) == 2 else (next(iter(m)), "single take")
        wav = os.path.join(tmp, f"{ln['id']}-{win}.wav")
        tighten(wav)
        if ln["id"] in SPEED:  # vo-speed.json: {"001": 1.1} speeds a line up, pitch kept
            sped = wav[:-4] + "-fast.wav"
            ff("-i", wav, "-af", f"atempo={SPEED[ln['id']]}", "-ar", "44100", "-ac", "1", sped)
            os.replace(sped, wav)
        after = measure(wav, words)
        picks.append((ln["id"], win, why))
        if rows:
            gap = GAP_PARAGRAPH if ln["para"] != prev_para else GAP_LINE
            gap += BEATS.get(rows[-1][0], 0.0) if rows[-1][0] != "CLIP" else 0.0  # vo-beats.json: a held beat after a punchline
            sil = os.path.join(tmp, f"gap-{ln['id']}.wav")
            ff("-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{gap:.2f}", sil)
            listing.append(sil)
            t += gap
        listing.append(wav)
        rows.append((ln["id"], ln["para"], t, t + after["dur"], ln["text"]))
        stats.append((ln["id"], words, after, ln["text"]))
        t += after["dur"]
        prev_para = ln["para"]
        if ln["id"] in clips:
            secs, label = clips[ln["id"]]
            sil = os.path.join(tmp, f"clip-{ln['id']}.wav")
            ff("-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{CLIP_LEAD + secs:.2f}", sil)
            listing.append(sil)
            rows.append(("CLIP", ln["para"], t + CLIP_LEAD, t + CLIP_LEAD + secs, label))
            t += CLIP_LEAD + secs
    level_lines([p for p in listing if not os.path.basename(p).startswith(("gap-", "clip-"))])
    with open(os.path.join(tmp, "list.txt"), "w") as f:
        f.writelines(f"file '{os.path.abspath(p).replace(os.sep, '/')}'\n" for p in listing)
    suffix = "-with-clips" if clips else ""
    out = os.path.join(video, f"voiceover-full{suffix}.mp3")
    ff("-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"),
       "-af", "loudnorm=I=-16:TP=-1.5:LRA=7", "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "192k", out)
    with open(os.path.join(video, f"vo-timings{suffix}.tsv"), "w", encoding="utf-8") as f:
        f.write("line\tpara\tstart\tend\ttext\n")
        f.writelines(f"{'' if i == 'CLIP' else 'L'}{i}\t{p}\t{mmss(a)}\t{mmss(b)}\t{txt}\n" for i, p, a, b, txt in rows)
    if clips:  # keep the clean build's picks/report as the main ones
        shutil.rmtree(tmp, ignore_errors=True)
        return out, t
    with open(os.path.join(vo, "picks.tsv"), "w", encoding="utf-8") as f:
        f.write("line\ttake\twhy\n")
        f.writelines(f"L{i}\t{w}\t{y}\n" for i, w, y in picks)
    report(video, stats, picks, t)
    return out, t


def report(video, stats, picks, total):
    long = [s for s in stats if s[1] >= 6] or stats
    pm, ps = st.mean(s[2]["wpm"] for s in long), st.pstdev(s[2]["wpm"] for s in long) or 1
    lm, ls = st.mean(s[2]["loud"] for s in stats), st.pstdev(s[2]["loud"] for s in stats) or 1
    flags = []
    for i, words, m, txt in stats:
        why = []
        if words >= 6 and abs(m["wpm"] - pm) > 2 * ps:
            why.append(f"pace {m['wpm']:.0f} wpm (avg {pm:.0f})")
        if abs(m["loud"] - lm) > 2 * ls:
            why.append(f"loudness {m['loud']:.1f} dB (avg {lm:.1f})")
        if m["longest"] > PAUSE_KEEP + 0.05:
            why.append(f"pause {m['longest']:.2f}s left")
        if why:
            flags.append(f"| L{i} | {'; '.join(why)} | {txt[:80]} |")
    names = [f"| L{i} | {txt[:90]} |" for i, _, _, txt in stats
             if re.search(r"Antetokounmpo|Adebayo|Haliburton|Banchero|Embiid|Maxey", txt)]
    a = sum(1 for p in picks if p[1] == "a")
    lines = ["# Voiceover check (Sheroski)\n",
             f"Total length: **{mmss(total)}**, {len(stats)} lines, average pace {pm:.0f} wpm, "
             f"average loudness {lm:.1f} dB. Takes kept: a={a}, b={len(picks) - a} (see vo/picks.tsv).\n",
             "## Outliers to listen to (more than 2 standard deviations from average, or a pause left over)\n",
             "| Line | Why | Text |", "|---|---|---|", *(flags or ["| none | none flagged | |"]),
             "\n## Name check: listen to these for pronunciation\n",
             "| Line | Text |", "|---|---|", *names]
    open(os.path.join(video, "vo-check.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))


def ids_arg(argv, flag):
    return {x.strip().zfill(3) for x in argv[argv.index(flag) + 1].split(",")} if flag in argv else set()


TAKES = "ab"
SPEED = {}
BEATS = {}


def main(argv):
    global TAKES
    if "--takes" in argv:  # e.g. --takes a : one take per line (half the credits)
        TAKES = argv[argv.index("--takes") + 1]
    video = argv[0].rstrip("/\\")
    lines = load_lines(video)
    only, redo = ids_arg(argv, "--only"), ids_arg(argv, "--redo")
    vo = os.path.join(video, "vo")
    os.makedirs(vo, exist_ok=True)
    if "--build-only" not in argv:
        k, jobs = key(), []
        for n, ln in enumerate(lines):
            if only and ln["id"] not in only:
                continue
            prev_t = lines[n - 1]["text"] if n else None
            next_t = lines[n + 1]["text"] if n + 1 < len(lines) else None
            for take in TAKES:
                path = os.path.join(vo, f"L{ln['id']}-{take}.mp3")
                if os.path.exists(path) and ln["id"] not in redo:
                    continue
                jobs.append((ln, prev_t, next_t, take, path, k))
        print(f"{len(lines)} lines, generating {len(jobs)} takes ({sum(len(j[0]['text']) for j in jobs)} chars)")
        with cf.ThreadPoolExecutor(4) as ex:
            for name, status in ex.map(lambda j: generate(*j), jobs):
                if status != "ok":
                    print(name, status)
    sp = os.path.join(video, "vo-speed.json")
    if os.path.exists(sp):
        SPEED.update({k.zfill(3): float(v) for k, v in json.load(open(sp)).items() if not k.startswith("_")})
    bp = os.path.join(video, "vo-beats.json")
    if os.path.exists(bp):
        BEATS.update({k.zfill(3): float(v) for k, v in json.load(open(bp)).items() if not k.startswith("_")})
    todo = [ln for ln in lines if not only or ln["id"] in only]
    missing = [ln["id"] for ln in todo for t in TAKES if not os.path.exists(os.path.join(vo, f"L{ln['id']}-{t}.mp3"))]
    if missing:
        sys.exit(f"missing takes for lines: {','.join(sorted(set(missing)))}; rerun to retry")
    out, total = build(video, todo)
    print(f"\nwrote {out} ({mmss(total)})")
    clips = load_clips(video)
    if clips and not only:
        out, total = build(video, todo, clips)
        print(f"wrote {out} ({mmss(total)}, {len(clips)} clip slots)")


if __name__ == "__main__":
    main(sys.argv[1:])
