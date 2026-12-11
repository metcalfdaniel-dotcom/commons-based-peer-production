#!/usr/bin/env python3
# SANITIZED PUBLIC-RELEASE COPY: workspace paths are environment-driven;
# private helper modules and chapter-order JSON are not published.
import os
"""W54 Task 5: extend the recovered base cover with full subtitles, compiler
credit and a small tooling credit. Original artwork is left untouched; the new
lines occupy an added footer band below it.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = Path(os.environ.get("AUDIOBOOK_WORKSPACE", "/path/to/workspace"))
BASE = W / "cover/base.png"
DRAFT = W / "cover/draft.png"

FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FR = "/System/Library/Fonts/Supplemental/Arial.ttf"

LINES = [
    ("Introducing Digital Humanities to Theology", FB, 21),
    ("Introducing Theology to Digital Humanities", FB, 21),
    ("Audiobook compiled by Daniel Metcalf", FR, 18),
    ("Narrated with Kokoro-82M · af_heart", FR, 13),
]

im = Image.open(BASE).convert("RGB")
w, h = im.size
coral = im.getpixel((8, h - 8))
pad = 180
canvas = Image.new("RGB", (w, h + pad), coral)
canvas.paste(im, (0, 0))
d = ImageDraw.Draw(canvas)

# Separator aligned with the existing white rule above the dark band.
d.line([(0, h), (w, h)], fill=(255, 255, 255), width=3)

ink = (28, 27, 26)
y = h + 24
for text, fontfile, size in LINES:
    font = ImageFont.truetype(fontfile, size)
    bbox = d.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    # Shrink only if needed to fit the cover width with a 24 px margin.
    while tw > w - 48 and size > 11:
        size -= 1
        font = ImageFont.truetype(fontfile, size)
        bbox = d.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
    d.text(((w - tw) / 2, y), text, font=font, fill=ink)
    y += size + 15

canvas.save(DRAFT, "PNG", optimize=True)
print(f"saved {DRAFT} size={canvas.size} bytes={DRAFT.stat().st_size} coral={coral}")
