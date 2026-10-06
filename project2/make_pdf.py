"""Build the Project 2 screenshot PDF: screenshots 1-12, each labelled with its handout part."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
OUT = BASE / "project2-screenshots.pdf"

DPI = 150
W, H = int(8.5 * DPI), int(11 * DPI)
M = int(0.5 * DPI)
F = r"C:\Windows\Fonts"
H1 = ImageFont.truetype(F + r"\arialbd.ttf", 30)
LBL = ImageFont.truetype(F + r"\arialbd.ttf", 22)

PAGES = [
    [(1, "1.1 Encrypt and Decrypt a File"), (2, "1.2 Encrypt the Same File Twice")],
    [(3, "1.3 Watching ECB Leak Information")],
    [(4, "2.1 Hashing"), (5, "2.2 Keyed Hashing")],
    [(6, "3.1 Generate a Keypair"), (7, "3.2 Publish Your Key"), (8, "3.3 Fingerprints")],
    [(9, "4.1 Encrypt and Decrypt"), (10, "4.2 Find the Hybrid Encryption"), (11, "4.3 Sign, Verify, and Break")],
    [(12, "5 SSH Keys")],
]


def page(first, shots):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    y = M
    if first:
        d.text((M, y), "Project 2: Cryptography - Vignesh Saravanakumar", font=H1, fill="black")
        y += 60
    ims = [Image.open(BASE / f"screenshot{n}.png").convert("RGB") for n, _ in shots]
    full = [im.height * (W - 2 * M) / im.width for im in ims]
    scale = min(1, (H - y - M - len(shots) * 70) / sum(full))
    for (n, label), im in zip(shots, ims):
        d.text((M, y), f"Screenshot {n} - {label}", font=LBL, fill="black")
        im = im.resize((int((W - 2 * M) * scale), int(im.height * (W - 2 * M) * scale / im.width)),
                       Image.LANCZOS)
        img.paste(im, (M, y + 34))
        d.rectangle([M - 1, y + 33, M + im.width, y + 34 + im.height], outline="grey")
        y += 34 + im.height + 34
    return img


pages = [page(i == 0, shots) for i, shots in enumerate(PAGES)]
assert sorted(n for p in PAGES for n, _ in p) == list(range(1, 13))
pages[0].save(OUT, "PDF", resolution=DPI, save_all=True, append_images=pages[1:])
print(f"wrote {OUT} ({len(pages)} pages, 12 screenshots)")
