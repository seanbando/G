"""Cipher board test clip for the Zodiac video (Yesterday-style signature graphic).

Beats (about 16 s at 30 fps, 1920x1080):
  0.0-4.5   the 340 sheet on dark teal; symbols shuffle while a counter types and climbs to 650,000
  4.5-9.5   symbols lock; the diagonal reading path draws itself in amber (down 1, right 2)
  9.5-10.8  one symbol flashes and slides one cell over (the copying mistake)
  10.8-16   sheet dims; the decoded first line types on with a cursor

Placeholder glyphs: the real version uses a scan of the actual 340 (FBI Vault),
cut into its 20x17 cells, in place of make_glyphs().

Usage: python3 saylo/tools/cipher_board.py <out.mp4>
"""
import math
import os
import random
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS, DUR = 1920, 1080, 30, 16.0
ROWS, COLS = 20, 17
TEAL, PAPER, INK, AMBER = (14, 30, 33), (214, 202, 176), (38, 34, 40), (224, 160, 64)
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"
TYPE = "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf"
GLYPH_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN = "I HOPE YOU ARE HAVING LOTS OF FUN\nIN TRYING TO CATCH ME"
random.seed(340)

CELL = 44
SHEET_W, SHEET_H = COLS * CELL + 80, ROWS * CELL + 80
SX, SY = (W - SHEET_W) // 2, (H - SHEET_H) // 2 + 10


def make_glyphs(n=63):
    chars = list("ABCDEFGHIJKLMNOPRSTUVWXYZ+/^<>#%&()|") + list("●○◇△▽■□⊕∧∨Λ▲◆▼")
    f = ImageFont.truetype(GLYPH_FONT, 34)
    out = []
    for i in range(n):
        ch = chars[i % len(chars)]
        im = Image.new("L", (CELL, CELL), 0)
        d = ImageDraw.Draw(im)
        b = d.textbbox((0, 0), ch, font=f)
        d.text(((CELL - (b[2] - b[0])) / 2 - b[0], (CELL - (b[3] - b[1])) / 2 - b[1]), ch, font=f, fill=255)
        if i >= len(chars):
            im = im.transpose(Image.FLIP_LEFT_RIGHT if i % 2 else Image.FLIP_TOP_BOTTOM)
        out.append(im)
    return out


GLYPHS = make_glyphs()
GRID = [[random.randrange(len(GLYPHS)) for _ in range(COLS)] for _ in range(ROWS)]
PATH = []
r = c = 0
for _ in range(34):
    PATH.append((r, c))
    r, c = r + 1, (c + 2) % COLS
    if r >= ROWS:
        break
SHIFT_CELL = PATH[9]

yy, xx = np.mgrid[0:H, 0:W]
VIGNETTE = np.clip(1.15 - 0.85 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2), 0.25, 1.0)[..., None]


def paper_base():
    im = Image.new("RGB", (SHEET_W, SHEET_H), PAPER)
    noise = (np.random.default_rng(1).normal(0, 10, (SHEET_H, SHEET_W, 1))).astype(np.int16)
    arr = np.clip(np.asarray(im).astype(np.int16) + noise, 0, 255).astype(np.uint8)
    im = Image.fromarray(arr)
    d = ImageDraw.Draw(im)
    for _ in range(14):  # faint fold lines and stains
        x = random.randrange(SHEET_W)
        d.line([(x, 0), (x + random.randint(-30, 30), SHEET_H)], fill=(196, 184, 158), width=1)
    return im


PAPER_IM = paper_base()
F_COUNT = ImageFont.truetype(TYPE, 34)
F_LABEL = ImageFont.truetype(MONO, 22)
F_PLAIN = ImageFont.truetype(TYPE, 58)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def draw_sheet(t):
    sheet = PAPER_IM.copy()
    ink = Image.new("RGB", (CELL, CELL), INK)
    shuffling = t < 4.5
    for ri in range(ROWS):
        for ci in range(COLS):
            g = GRID[ri][ci]
            if shuffling:
                g = (g + int(t * 14) * (ri * 7 + ci * 3 + 1)) % len(GLYPHS)
            x, y = 40 + ci * CELL, 40 + ri * CELL
            if (ri, ci) == SHIFT_CELL and t >= 9.5:
                x += int(CELL * ease((t - 9.9) / 0.6))
            sheet.paste(ink, (x, y), GLYPHS[g])
    return sheet


def path_overlay(t):
    """Amber reading path, drawn progressively between 4.5 and 9.5 s."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if t < 4.5:
        return layer
    d = ImageDraw.Draw(layer)
    prog = ease((t - 4.5) / 5.0) * (len(PATH) - 1)
    pts = [(SX + 40 + c * CELL + CELL / 2, SY + 40 + r * CELL + CELL / 2) for r, c in PATH]
    n = int(prog)
    for i in range(n + 1):
        x, y = pts[i]
        d.rounded_rectangle([x - CELL / 2 + 3, y - CELL / 2 + 3, x + CELL / 2 - 3, y + CELL / 2 - 3], 6,
                            outline=AMBER + (230,), width=3)
    for i in range(n):
        a, b = pts[i], pts[i + 1]
        if abs(b[0] - a[0]) > CELL * 3:  # wrap-around: no line across the sheet
            continue
        d.line([a, b], fill=AMBER + (170,), width=3)
    if n < len(PATH) - 1:
        a, b = pts[n], pts[n + 1]
        f = prog - n
        if abs(b[0] - a[0]) <= CELL * 3:
            d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=AMBER + (220,), width=3)
    glow = layer.filter(ImageFilter.GaussianBlur(6))
    return Image.alpha_composite(glow, layer)


def typed(text, t0, t, cps=28):
    n = max(0, int((t - t0) * cps))
    return text[:n], n < len(text)


def frame(i):
    t = i / FPS
    bg = Image.new("RGB", (W, H), TEAL)
    sheet = draw_sheet(t)
    if 9.5 <= t < 10.8 and int(t * 8) % 2 == 0:  # flash the shifted cell
        r, c = SHIFT_CELL
        ImageDraw.Draw(sheet).rectangle([40 + c * CELL, 40 + r * CELL, 40 + (c + 1) * CELL, 40 + (r + 1) * CELL],
                                        outline=(200, 40, 30), width=4)
    shadow = Image.new("RGBA", (SHEET_W + 60, SHEET_H + 60), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([30, 30, SHEET_W + 30, SHEET_H + 30], fill=(0, 0, 0, 150))
    bg.paste(shadow.filter(ImageFilter.GaussianBlur(18)), (SX - 20, SY - 10), shadow.filter(ImageFilter.GaussianBlur(18)))
    bg.paste(sheet, (SX, SY))
    img = Image.alpha_composite(bg.convert("RGBA"), path_overlay(t))
    d = ImageDraw.Draw(img)

    # counter (top-left), typed label then the number climbs
    lab, typing = typed("ARRANGEMENTS TESTED", 0.4, t)
    d.text((70, 60), lab + ("_" if typing or int(t * 3) % 2 else ""), font=F_COUNT, fill=AMBER)
    if t >= 1.2:
        k = ease((t - 1.2) / 3.2)
        num = int(650000 * (k ** 2))
        d.text((70, 104), f"{num:,}", font=ImageFont.truetype(TYPE, 64), fill=(236, 228, 210))
    d.text((70, H - 60), "Z340 · MAILED NOV 8, 1969", font=F_LABEL, fill=(200, 196, 186))

    # plaintext reveal
    if t >= 10.8:
        k = ease((t - 10.8) / 0.6)
        dim = Image.new("RGBA", (W, H), (6, 14, 16, int(170 * k)))
        img = Image.alpha_composite(img, dim)
        d = ImageDraw.Draw(img)
        txt, typing = typed(PLAIN, 11.3, t, cps=26)
        y = H // 2 - 70
        for li, line in enumerate(txt.split("\n")):
            bw = d.textlength(PLAIN.split("\n")[li], font=F_PLAIN)
            d.text(((W - bw) / 2, y + li * 82), line, font=F_PLAIN, fill=(240, 232, 214))
        if typing or int(t * 2.5) % 2:
            last = txt.split("\n")[-1]
            li = len(txt.split("\n")) - 1
            bw = d.textlength(PLAIN.split("\n")[li], font=F_PLAIN)
            cx = (W - bw) / 2 + d.textlength(last, font=F_PLAIN)
            d.rectangle([cx + 4, y + li * 82 + 8, cx + 30, y + li * 82 + 62], fill=AMBER)

    d.text((W - 70 - d.textlength("FBI", font=F_LABEL), H - 60), "FBI", font=F_LABEL, fill=(236, 232, 222, 170))

    # push-in, grade, grain
    s = 1.0 + 0.06 * (t / DUR)
    cw, ch = int(W / s), int(H / s)
    img = img.convert("RGB").crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.BILINEAR)
    a = np.asarray(img).astype(np.float32)
    a = a * VIGNETTE + np.random.default_rng(i).normal(0, 7, (H, W, 1))
    a[..., 2] *= 1.03  # cool shadows
    return np.clip(a, 0, 255).astype(np.uint8)


def audio(path):
    sr = 48000
    n = int(sr * DUR)
    t = np.arange(n) / sr
    rng = np.random.default_rng(7)
    out = 0.05 * np.sin(2 * np.pi * 49 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.1 * t))
    out += 0.01 * np.convolve(rng.normal(0, 1, n), np.ones(200) / 200, "same")

    def click(at, vol=0.35):
        i0 = int(at * sr)
        L = int(0.018 * sr)
        if i0 + L < n:
            env = np.exp(-np.linspace(0, 9, L))
            out[i0:i0 + L] += vol * rng.normal(0, 1, L) * env

    for k in range(len("ARRANGEMENTS TESTED")):
        click(0.4 + k / 28)
    for k in range(48):  # shuffle rattle
        click(1.2 + k * 0.07, 0.12)
    for k in range(len(PLAIN)):
        if PLAIN[k] != " ":
            click(11.3 + k / 26)
    i0 = int(9.9 * sr)  # thud on the shift
    L = int(0.4 * sr)
    out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * 60 * t[:L]) * np.exp(-np.linspace(0, 6, L))
    pcm = (np.clip(out, -1, 1) * 32000).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())


def main(out):
    wav = out + ".wav"
    audio(wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close()
    p.wait()
    os.remove(wav)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "cipher_board_test.mp4")
