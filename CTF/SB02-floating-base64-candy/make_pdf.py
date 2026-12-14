"""Build the SkillBit Challenge #2 submission PDF: one page per challenge.

Each page: title, then the accepted answer, then the work used to get there.
A challenge page is skipped until all of its screenshots exist.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
SHOTS = BASE / "screenshots"
OUT = BASE / "sb2-screenshots.pdf"

DPI = 150
W, H = int(8.5 * DPI), int(11 * DPI)
M = int(0.5 * DPI)
F = r"C:\Windows\Fonts"
H1 = ImageFont.truetype(F + r"\arialbd.ttf", 34)
LBL = ImageFont.truetype(F + r"\arialbd.ttf", 24)


def page(heading, shots):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    d.text((M, M), heading, font=H1, fill="black")
    y = M + 60
    ims = [Image.open(SHOTS / name).convert("RGB") for _, name in shots]
    # One scale for every shot on the page so they all fit
    full = [im.height * (W - 2 * M) / im.width for im in ims]
    scale = min(1, (H - y - M - len(shots) * 70) / sum(full))
    for (label, _), im in zip(shots, ims):
        d.text((M, y), label, font=LBL, fill=(200, 50, 20))
        im = im.resize((int((W - 2 * M) * scale), int(im.height * (W - 2 * M) * scale / im.width)),
                       Image.LANCZOS)
        img.paste(im, (M, y + 36))
        d.rectangle([M - 1, y + 35, M + im.width, y + 36 + im.height], outline="grey")
        y += 36 + im.height + 34
    return img


PAGES = [
    ("Challenge 1: Floating", [
        ("Floating - 1. Flag accepted", "sb2-c1-01-accepted.png"),
        ("Floating - 2. Process (Python)", "sb2-c1-02-python-struct.png"),
    ]),
    ("Challenge 2: 64 Types of Candy", [
        ("64 Types of Candy - 1. Flag accepted", "sb2-c2-01-accepted.png"),
        ("64 Types of Candy - 2. Process (base64 -d)", "sb2-c2-02-base64-decode.png"),
    ]),
]
pages = []
for heading, shots in PAGES:
    missing = [n for _, n in shots if not (SHOTS / n).exists()]
    if missing:
        print("skipping", heading, "- missing", ", ".join(missing))
        continue
    pages.append(page(heading, shots))

pages[0].save(OUT, "PDF", resolution=DPI, save_all=True, append_images=pages[1:])
print(f"wrote {OUT} ({len(pages)} page{'s' * (len(pages) != 1)})")
