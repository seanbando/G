"""Shorten only truly silent gaps, with no speed change, compression or limiter.

Usage:
    python3 tools/gentle_trim.py <in.mp3> <out.mp3> [--keep 0.22] [--gain-db 8]

Finds silences with ffmpeg silencedetect (-40 dB, 0.15 s+), shrinks each one to --keep
seconds with a 15 ms equal-power crossfade, cuts trailing silence, then applies plain gain
(capped so peaks stay under -1 dBFS). The creator dislikes the compressed "amplified" sound,
so nothing else touches the audio.
"""
import argparse
import re
import subprocess

import numpy as np

SR = 44100


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"), ap.add_argument("out")
    ap.add_argument("--keep", type=float, default=0.22)
    ap.add_argument("--gain-db", type=float, default=8.0)
    a = ap.parse_args()
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.inp, "-af", "silencedetect=noise=-40dB:d=0.15",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(v) for v in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(v) for v in re.findall(r"silence_end: ([\d.]+)", log)]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", a.inp, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32).copy()
    dur = len(x) / SR
    f = int(0.015 * SR)
    ramp = np.sin(np.linspace(0, np.pi / 2, f)) ** 2
    cuts = []
    for s, e in zip(st, en):
        if e >= dur - 0.01:
            cuts.append((int((s + 0.12) * SR), len(x)))
        elif e - s > a.keep:
            cuts.append((int((s + a.keep / 2) * SR), int((e - a.keep / 2) * SR)))
    segs, pos = [], 0
    for s, e in cuts:
        if e >= len(x):
            segs.append(x[pos:s]); pos = len(x); break
        seg = x[pos:s + f].copy()
        seg[-f:] = seg[-f:] * (1 - ramp) + x[e:e + f] * ramp
        segs.append(seg); pos = e + f
    segs.append(x[pos:])
    y = np.concatenate(segs)
    g = min(10 ** (a.gain_db / 20), 0.89 / max(np.max(np.abs(y)), 1e-9))
    y = (y * g).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-c:a", "libmp3lame", "-b:a", "192k", a.out], input=y.tobytes(), check=True)
    print(f"{len(cuts)} gaps trimmed, {len(y) / SR:.2f}s long, gain {20 * np.log10(g):.1f} dB")


if __name__ == "__main__":
    main()
