"""Free local word timings with faster-whisper (no ElevenLabs credits).

Usage: python3 tools/local_words.py <audio.mp3> <words.json>   (pip install faster-whisper)
Writes {"words": [{"text", "start", "end"}, ...]} and prints the transcript.
"""
import json
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
model = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = model.transcribe(np.frombuffer(raw, np.float32), word_timestamps=True)
words = [{"text": w.word.strip(), "start": round(w.start, 2), "end": round(w.end, 2)} for s in segs for w in s.words]
json.dump({"words": words}, open(sys.argv[2], "w"), indent=0)
print(" ".join(w["text"] for w in words))
