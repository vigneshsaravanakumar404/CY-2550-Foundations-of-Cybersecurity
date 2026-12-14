"""Build the SkillBit Challenge #0 submission PDF: one page per challenge."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
SHOTS = str(BASE / "screenshots")
OUT = str(BASE / "sb0-screenshots.pdf")

DPI = 150
W, H = int(8.5 * DPI), int(11 * DPI)
M = int(0.5 * DPI)
F = r"C:\Windows\Fonts"
H1 = ImageFont.truetype(F + r"\arialbd.ttf", 34)
LBL = ImageFont.truetype(F + r"\arialbd.ttf", 24)
SUB = ImageFont.truetype(F + r"\arial.ttf", 20)


def page(title, shots, header=None):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    y = M
    if header:
        d.text((M, y), header, font=SUB, fill=(90, 90, 90))
        y += 36
    d.text((M, y), title, font=H1, fill="black")
    y += 60
    slot = (H - y - M) // len(shots)
    for label, name in shots:
        d.text((M, y), label, font=LBL, fill=(200, 50, 20))
        s = Image.open(f"{SHOTS}\\{name}").convert("RGB")
        s.thumbnail((W - 2 * M, slot - 60), Image.LANCZOS)
        img.paste(s, (M, y + 36))
        d.rectangle([M - 1, y + 35, M + s.width, y + 36 + s.height], outline="grey")
        y += 36 + s.height + 40
    return img


p1 = page("Challenge 1: Stacked Logs", [
    ("Step 1 - Searched server.log for ERROR; traceback leaks the flag",
     "sb0-c1-01-browser-find-error.png"),
    ("Step 2 - Flag accepted", "sb0-c1-03-accepted.png"),
], header="SkillBit Challenge #0  |  Vignesh Saravanakumar (vignesh404)  |  CY2550")
p2 = page("Challenge 2: .HiddenFiles", [
    ("Step 1 - ls -la ~ shows .hidden_flag; cat .hidden_flag prints the flag",
     "sb0-c2-01-ls-la-cat-flag.png"),
    ("Step 2 - Flag accepted", "sb0-c2-02-accepted.png"),
])

p1.save(OUT, "PDF", resolution=DPI, save_all=True, append_images=[p2])
print("wrote", OUT)
