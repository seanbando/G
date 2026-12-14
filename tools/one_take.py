"""Record the whole script as ONE continuous ElevenLabs take (no line-by-line stitching).

Usage: python3 tools/one_take.py <vo.md> <out.mp3/.wav> [--speed 1.0] [--format pcm_44100]
Uses the Yaboy narrator voice and the default settings from generate_voiceovers.py.
"""
import argparse
import os
import sys

from elevenlabs.client import ElevenLabs
from elevenlabs.types import VoiceSettings

sys.path.insert(0, os.path.dirname(__file__))
from generate_voiceovers import FORMAT, MODEL, SETTINGS, VOICES  # noqa: E402
from make_voiceover import parse  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("script"), ap.add_argument("out")
ap.add_argument("--speed", type=float, default=1.0)
ap.add_argument("--format", default=FORMAT, help="e.g. pcm_44100 (lossless; out should be .wav), mp3_44100_192")
a = ap.parse_args()
_, lines = parse(a.script)
text = "\n\n".join(t for _, _, t, _ in lines)
audio = ElevenLabs().text_to_speech.convert(
    voice_id=VOICES["NARRATOR"], text=text, model_id=MODEL, output_format=a.format,
    voice_settings=VoiceSettings(speed=a.speed, **SETTINGS))
data = b"".join(audio)
if a.format.startswith("pcm_"):
    import subprocess
    rate = a.format.split("_")[1]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", rate, "-ac", "1", "-i", "-", a.out],
                   input=data, check=True)
else:
    with open(a.out, "wb") as f:
        f.write(data)
print(f"wrote {a.out} ({len(text)} chars, one take)")
