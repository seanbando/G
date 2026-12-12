"""Record the whole script as ONE continuous ElevenLabs take (no line-by-line stitching).

Usage: python3 tools/one_take.py <vo.md> <out.mp3> [--speed 1.0]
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
a = ap.parse_args()
_, lines = parse(a.script)
text = "\n\n".join(t for _, _, t, _ in lines)
audio = ElevenLabs().text_to_speech.convert(
    voice_id=VOICES["NARRATOR"], text=text, model_id=MODEL, output_format=FORMAT,
    voice_settings=VoiceSettings(speed=a.speed, **SETTINGS))
with open(a.out, "wb") as f:
    for chunk in audio:
        f.write(chunk)
print(f"wrote {a.out} ({len(text)} chars, one take)")
