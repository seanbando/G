"""Digital case desk test clip for the Zodiac video (replaces filmed desk footage).

Beats (14 s, 1920x1080, 30 fps):
  0.0-3.0   dark desk under a lamp; first envelope slides in; date card types on
  3.0-7.2   the letter slides over it; a magnifier glides onto one line; an amber underline draws
  7.2-9.8   two more envelopes fan out: three newsrooms, same day
  9.8-14    a theory card slides in, three test lines type on, then a red verdict stamp slams down

Placeholders: the letter and envelopes are drawn, not scanned. The real build pastes
FBI Vault / archive scans in place of make_letter() and make_envelope().

Usage: python3 saylo/tools/case_desk.py <out.mp4>
"""
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS, DUR = 1920, 1080, 30, 14.0
AMBER, RED, INKC = (224, 160, 64), (178, 34, 28), (30, 30, 52)
TYPE = "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf"
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"
HAND = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
ANTON = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts", "Anton-Regular.ttf")
rng = np.random.default_rng(31)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def desk():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    grain = np.sin(yy / 9 + 3 * np.sin(xx / 260) + rng.normal(0, 0.15, (H, W))) * 0.5 + 0.5
    base = np.stack([46 + 22 * grain, 30 + 14 * grain, 20 + 9 * grain], -1)
    lamp = np.clip(1.25 - (((xx - W * 0.55) / (W * 0.55)) ** 2 + ((yy - H * 0.42) / (H * 0.62)) ** 2), 0.12, 1.25)
    return Image.fromarray(np.clip(base * lamp[..., None], 0, 255).astype(np.uint8))


DESK = desk()
YY, XX = np.mgrid[0:H, 0:W]
VIG = np.clip(1.2 - 0.9 * (((XX - W / 2) / (W / 2)) ** 2 + ((YY - H / 2) / (H / 2)) ** 2), 0.3, 1)[..., None]


def paper(w, h, tone=(226, 216, 192)):
    a = np.clip(np.full((h, w, 3), tone, np.float32) + rng.normal(0, 6, (h, w, 1)), 0, 255).astype(np.uint8)
    im = Image.fromarray(a).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], outline=(180, 168, 140, 255), width=2)
    return im


def make_envelope(to, date):
    im = paper(620, 330, (214, 200, 168))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(HAND, 30)
    d.text((170, 150), "EDITOR", font=f, fill=INKC)
    d.text((170, 190), to, font=f, fill=INKC)
    d.text((170, 230), "SAN FRANCISCO CALIF", font=ImageFont.truetype(HAND, 24), fill=INKC)
    # postmark
    d.ellipse([40, 30, 170, 160], outline=(60, 60, 80, 200), width=4)
    fm = ImageFont.truetype(TYPE, 20)
    d.text((62, 72), date[:6], font=fm, fill=(60, 60, 80, 220))
    d.text((70, 98), date[7:], font=fm, fill=(60, 60, 80, 220))
    for k in range(4):
        d.line([(180, 50 + k * 14), (300, 50 + k * 14)], fill=(60, 60, 80, 170), width=3)
    d.rectangle([520, 26, 592, 106], fill=(150, 60, 50, 255))  # stamp
    return im


LINES = ["DEAR EDITOR", "THIS IS THE MURDERER OF", "THE 2 TEEN AGERS LAST", "CHRISTMASS AT LAKE HERMAN",
         "...", "I WILL CRUISE AROUND ALL", "WEEKEND KILLING LONE", "PEOPLE IN THE NIGHT", "...", "[PLACEHOLDER: REAL SCAN]"]
KEY = (5, 7)  # lines under the magnifier / underline


def make_letter():
    im = paper(700, 900)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(HAND, 34)
    for i, ln in enumerate(LINES):
        d.text((60, 70 + i * 78), ln, font=f, fill=(24, 40, 120) if "PLACEHOLDER" not in ln else (150, 60, 50))
    return im


def make_card():
    im = paper(820, 520, (232, 226, 210))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 820, 70], fill=(40, 52, 58, 255))
    d.text((30, 14), "THEORY 1", font=ImageFont.truetype(TYPE, 36), fill=AMBER)
    d.text((40, 100), "ARTHUR LEIGH ALLEN", font=ImageFont.truetype(ANTON, 64), fill=(30, 30, 30))
    for y in range(210, 500, 48):
        d.line([(40, y), (780, y)], fill=(170, 190, 210), width=2)
    return im


ENV1 = make_envelope("S.F. CHRONICLE", "JUL 31 1969")
ENV2 = make_envelope("S.F. EXAMINER", "JUL 31 1969")
ENV3 = make_envelope("VALLEJO TIMES-HERALD", "JUL 31 1969")
LETTER = make_letter()
CARD = make_card()
TESTS = ["PRINTS (STINE CAB) ........ NO MATCH", "HANDWRITING ............... NO MATCH", "DNA, 2002 ................. NO MATCH"]
F_TEST = ImageFont.truetype(TYPE, 30)
F_DATE = ImageFont.truetype(TYPE, 40)
F_TAG = ImageFont.truetype(MONO, 22)


def place(canvas, im, cx, cy, ang, scale=1.0, shadow=True):
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    r = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    x, y = int(cx - r.width / 2), int(cy - r.height / 2)
    if shadow:
        sh = Image.new("RGBA", r.size, (0, 0, 0, 0))
        sh.putalpha(r.getchannel("A").point(lambda v: int(v * 0.55)))
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        canvas.alpha_composite(sh, (x + 18, y + 22))
    canvas.alpha_composite(r, (x, y))
    return x, y, r


def slide(t, t0, dur, start, end):
    k = ease((t - t0) / dur)
    return start + (end - start) * k


def typed(text, t0, t, cps=30):
    n = max(0, int((t - t0) * cps))
    return text[:n], n < len(text)


def frame(i):
    t = i / FPS
    c = DESK.convert("RGBA")
    # envelopes
    if t >= 0.4:
        place(c, ENV1, slide(t, 0.4, 1.1, -500, 760), 560, slide(t, 0.4, 1.1, 14, -6))
    if t >= 7.2:
        place(c, ENV2, slide(t, 7.2, 0.9, 2400, 1180), slide(t, 7.2, 0.9, 820, 300), slide(t, 7.2, 0.9, -20, 8))
    if t >= 7.9:
        place(c, ENV3, slide(t, 7.9, 0.9, 2400, 1320), slide(t, 7.9, 0.9, 1200, 700), slide(t, 7.9, 0.9, 25, -4))
    # letter
    lx, ly, lang = 980, 540, -3
    if t >= 3.0:
        lx = slide(t, 3.0, 1.0, 2500, 980)
        x, y, r = place(c, LETTER, lx, ly, lang)
        letter_origin = (x, y)
    # underline + magnifier on the key line (letter is almost upright, so approximate in canvas coords)
    if 4.6 <= t:
        d = ImageDraw.Draw(c)
        k = ease((t - 4.6) / 1.4)
        y0 = ly - 450 + 70 + KEY[0] * 78 + 44
        for j, li in enumerate(range(KEY[0], KEY[1] + 1)):
            kk = min(max(k * 3 - j, 0), 1)
            if kk > 0:
                yl = y0 + j * 78
                d.line([(lx - 300, yl), (lx - 300 + 560 * kk, yl)], fill=AMBER + (255,), width=5)
    if 5.0 <= t < 9.8:
        mx = slide(t, 5.0, 1.3, 1700, lx - 60)
        my = ly - 450 + 70 + 6 * 78 + 20
        R = 150
        src = c.crop((int(mx - R / 1.9), int(my - R / 1.9), int(mx + R / 1.9), int(my + R / 1.9))).resize((2 * R, 2 * R), Image.LANCZOS)
        mask = Image.new("L", (2 * R, 2 * R), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
        sh = Image.new("RGBA", (2 * R + 60, 2 * R + 60), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([30, 30, 2 * R + 30, 2 * R + 30], fill=(0, 0, 0, 140))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), (int(mx - R - 10), int(my - R - 6)))
        c.paste(src, (int(mx - R), int(my - R)), mask)
        d = ImageDraw.Draw(c)
        d.ellipse([mx - R, my - R, mx + R, my + R], outline=(40, 34, 28), width=16)
        d.ellipse([mx - R + 6, my - R + 6, mx + R - 6, my + R - 6], outline=(150, 130, 100), width=3)
        d.line([(mx + R * 0.7, my + R * 0.7), (mx + R * 1.45, my + R * 1.45)], fill=(40, 34, 28), width=34)
    # theory card
    if t >= 9.8:
        dim = Image.new("RGBA", (W, H), (0, 0, 0, int(150 * ease((t - 9.8) / 0.5))))
        c = Image.alpha_composite(c, dim)
        cx = slide(t, 9.8, 0.8, -600, W / 2)
        card = CARD.copy()
        d = ImageDraw.Draw(card)
        for j, line in enumerate(TESTS):
            txt, _ = typed(line, 10.6 + j * 0.9, t, cps=42)
            d.text((44, 222 + j * 96), txt, font=F_TEST, fill=(30, 30, 30))
        place(c, card, cx, H / 2, 1.5)
        if t >= 13.0:
            k = ease((t - 13.0) / 0.18)
            s = 2.2 - 1.2 * k
            st = Image.new("RGBA", (560, 150), (0, 0, 0, 0))
            sd = ImageDraw.Draw(st)
            sd.rectangle([6, 6, 553, 143], outline=RED + (235,), width=10)
            fs = ImageFont.truetype(ANTON, 104)
            bw = sd.textlength("UNPROVEN", font=fs)
            sd.text(((560 - bw) / 2, 6), "UNPROVEN", font=fs, fill=RED + (235,))
            st.putalpha(st.getchannel("A").point(lambda v: int(v * min(1, k * 1.5))))
            place(c, st, W / 2 + 140, H / 2 + 120, -12, s, shadow=False)
    d = ImageDraw.Draw(c)
    if t < 9.8:
        txt, typing = typed("JULY 31, 1969", 0.8, t)
        d.text((70, 60), txt + ("_" if typing or int(t * 3) % 2 else ""), font=F_DATE, fill=AMBER)
        d.text((70, 112), "THREE NEWSROOMS · ONE DAY" if t >= 8.6 else "", font=F_TAG, fill=(220, 214, 200))
    d.text((W - 70 - d.textlength("FBI", font=F_TAG), H - 60), "FBI", font=F_TAG, fill=(236, 232, 222, 170))
    # push-in, grade, grain
    s = 1.0 + 0.05 * (t / DUR)
    cw, ch = int(W / s), int(H / s)
    img = c.convert("RGB").crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.BILINEAR)
    a = np.asarray(img).astype(np.float32) * VIG + np.random.default_rng(i).normal(0, 5, (H, W, 1))
    return np.clip(a, 0, 255).astype(np.uint8)


def audio(path):
    sr = 48000
    n = int(sr * DUR)
    t = np.arange(n) / sr
    r = np.random.default_rng(5)
    out = 0.045 * np.sin(2 * np.pi * 52 * t) + 0.008 * np.convolve(r.normal(0, 1, n), np.ones(300) / 300, "same")

    def burst(at, dur, vol, smooth):
        i0, L = int(at * sr), int(dur * sr)
        if i0 + L < n:
            x = np.convolve(r.normal(0, 1, L), np.ones(smooth) / smooth, "same")
            out[i0:i0 + L] += vol * x * np.hanning(L)

    for at in (0.4, 3.0, 7.2, 7.9, 9.8):  # paper slides
        burst(at, 0.5, 0.5, 6)
    for k in range(len("JULY 31, 1969")):
        burst(0.8 + k / 30, 0.018, 0.5, 1)
    for j, line in enumerate(TESTS):
        for k in range(0, len(line), 2):
            burst(10.6 + j * 0.9 + k / 42, 0.015, 0.35, 1)
    i0, L = int(13.0 * sr), int(0.35 * sr)
    out[i0:i0 + L] += 0.7 * np.sin(2 * np.pi * 70 * t[:L]) * np.exp(-np.linspace(0, 7, L))
    burst(13.0, 0.08, 0.8, 2)
    pcm = (np.clip(out, -1, 1) * 32000).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())


def main(out):
    wav = out + ".wav"
    audio(wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "slow", "-crf", "24",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close()
    p.wait()
    os.remove(wav)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "case_desk_test.mp4")
