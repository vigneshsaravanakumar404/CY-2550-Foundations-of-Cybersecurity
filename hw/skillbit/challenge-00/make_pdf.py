"""Build the SkillBit Challenge #0 submission PDF from labeled screenshots."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

BASE = r"<repo-root>\hw\skillbit\challenge-00"
SHOTS = BASE + r"\screenshots"
OUT = BASE + r"\sb0-screenshots.pdf"

DPI = 150
W, H = int(8.5 * DPI), int(11 * DPI)
M = int(0.6 * DPI)
F = r"C:\Windows\Fonts"
font = lambda name, size: ImageFont.truetype(f"{F}\\{name}", size)
H1, H2, BODY, SMALL = (font("arialbd.ttf", 40), font("arialbd.ttf", 30),
                       font("arial.ttf", 24), font("arialbd.ttf", 20))
ACCENT, GREY = (200, 50, 20), (90, 90, 90)


def wrap(draw, y, text, f=BODY, fill="black", width=85):
    for para in text.split("\n"):
        for line in textwrap.wrap(para, width) or [""]:
            draw.text((M, y), line, font=f, fill=fill)
            y += f.size + 10
    return y


def page(label, title, shot, before, after=""):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    d.text((M, M), label, font=SMALL, fill=ACCENT)
    y = M + 32
    d.text((M, y), title, font=H2, fill="black")
    y = wrap(d, y + 55, before) + 15
    s = Image.open(f"{SHOTS}\\{shot}").convert("RGB")
    s.thumbnail((W - 2 * M, H - y - M - 160), Image.LANCZOS)
    img.paste(s, (M, y))
    d.rectangle([M - 1, y - 1, M + s.width, y + s.height], outline=GREY)
    if after:
        wrap(d, y + s.height + 20, after)
    return img


cover = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(cover)
y = M + 40
d.text((M, y), "SkillBit Challenge #0", font=H1, fill="black")
y = wrap(d, y + 65, "Vignesh Saravanakumar  |  SkillBit: vignesh404  |  CY2550  |  9/25/2026",
         fill=GREY) + 40
wrap(d, y,
     "Challenge 1 - Stacked Logs: SOLVED\n"
     "Flag: MetaCTF{unhandl3d_3xc3pt10ns_l34k_s3cr3ts}\n\n"
     "Challenge 2 - .HiddenFiles: SOLVED\n"
     "Flag: SkillBit{n0t_l3tt1ng_4_d0t_g3t_th3_b3tt3r_0f_m3}")

pages = [
    page("CHALLENGE 1 - STACKED LOGS", "Step 1: Search the log for ERROR",
         "sb0-c1-01-browser-find-error.png",
         "I opened server.log in the browser and used Ctrl+F to search for \"ERROR\". "
         "The log is almost all normal INFO lines, so the one ERROR is the weird entry.",
         "The error's \"Local variables\" section printed the flag:\n"
         "flag = 'MetaCTF{unhandl3d_3xc3pt10ns_l34k_s3cr3ts}'"),
    page("CHALLENGE 1 - STACKED LOGS", "Step 2: Flag accepted",
         "sb0-c1-03-accepted.png",
         "Submitted the flag on SkillBit (user vignesh404). Result: Solved, 50/50 points."),
    page("CHALLENGE 2 - .HIDDENFILES", "Step 1: List hidden files and read the flag",
         "sb0-c2-01-ls-la-cat-flag.png",
         "Files starting with \".\" are hidden in Linux. In the challenge's SSH shell:",
         "ls -la ~   ->  shows hidden files, including .hidden_flag\n"
         "cat .hidden_flag   ->  SkillBit{n0t_l3tt1ng_4_d0t_g3t_th3_b3tt3r_0f_m3}"),
    page("CHALLENGE 2 - .HIDDENFILES", "Step 2: Flag accepted",
         "sb0-c2-02-accepted.png",
         "Submitted the flag on SkillBit (user vignesh404). Result: Solved, 50/50 points."),
]

cover.save(OUT, "PDF", resolution=DPI, save_all=True, append_images=pages)
print("wrote", OUT, 1 + len(pages), "pages")
