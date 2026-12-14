"""Build the SkillBit Challenge #1 submission PDF: one page per challenge."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
SHOTS = str(BASE / "screenshots")
OUT = str(BASE / "sb1-screenshots.pdf")

DPI = 150
W, H = int(8.5 * DPI), int(11 * DPI)
M = int(0.5 * DPI)
F = r"C:\Windows\Fonts"
H1 = ImageFont.truetype(F + r"\arialbd.ttf", 34)
JP = ImageFont.truetype(F + r"\YuGothB.ttc", 34)  # only for the ツ; it renders "\" as ¥
LBL = ImageFont.truetype(F + r"\arialbd.ttf", 24)


def title(d, parts):
    x = M
    for text, font in parts:
        d.text((x, M), text, font=font, fill="black")
        x += d.textlength(text, font=font)


def page(parts, shots):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    title(d, parts)
    y = M + 60
    ims = [Image.open(f"{SHOTS}\\{name}").convert("RGB") for _, name in shots]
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


p1 = page([("Challenge 1: \u00af\\_(", H1), ("\u30c4", JP), (")_/\u00af", H1)], [
    ("1. Process", "sb1-c1-01-python-loop.png"),
    ("2. Flag accepted", "sb1-c1-02-accepted.png"),
])
p2 = page([("Challenge 2: What's ROTten Into You?", H1)], [
    ("1. Process", "sb1-c2-01-rot-bruteforce.png"),
    ("2. Flag accepted", "sb1-c2-02-accepted.png"),
])

p1.save(OUT, "PDF", resolution=DPI, save_all=True, append_images=[p2])
print("wrote", OUT)
