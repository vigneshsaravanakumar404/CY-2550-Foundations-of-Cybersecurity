"""Build project2-submission.pdf in question order: each section's screenshot(s) right after its
heading, followed by the written answer. Plain text; puzzles.md is placed under Part 6."""
import html, re, subprocess, tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "project2-submission.pdf"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# heading text -> screenshot numbers that belong to it
SHOTS = {"1.1": [1], "1.2": [2], "1.3": [3], "2.1": [4], "2.2": [5], "3.1": [6], "3.2": [7],
         "3.3": [8], "4.1": [9], "4.2": [10], "4.3": [11], "Part 5": [12]}

answers = (BASE / "answers.md").read_text(encoding="utf-8")
puzzles = (BASE / "puzzles.md").read_text(encoding="utf-8").split("\n", 1)[1]  # drop its title line
text = answers.replace("See puzzles.md.", puzzles.strip())
text = re.sub(r"^See screenshot \d+\.\s*", "", text, flags=re.M)  # the image is shown instead

body, used, pending = [], [], None  # pending: a "Part N" title waiting for its first sub-question
for line in text.split("\n"):
    if line.startswith("#"):
        title = line.lstrip("#").strip()
        shots = SHOTS.get(title, [])
        used += shots
        if title.startswith("Part") and not shots:
            if pending:
                body.append(f"<b>{html.escape(pending)}</b>")
            pending = title
            continue
        head = (f"<b>{html.escape(pending)}</b><br><br>" if pending else "") + f"<b>{html.escape(title)}</b>"
        pending = None
        imgs = "".join(f'Screenshot {n}<img src="{(BASE / f"screenshot{n}.png").as_uri()}">' for n in shots)
        # Part title, heading and screenshot(s) stay together on one page
        body.append(f'<div class="shot">{head}<br>{imgs}</div>' if shots else head)
    elif pending and not line.strip():
        continue
    else:
        if pending:
            body.append(f"<b>{html.escape(pending)}</b>")
            pending = None
        body.append(html.escape(line))
assert sorted(used) == list(range(1, 13)), used

doc = ('<!doctype html><html><head><meta charset="utf-8"><style>'
       'body{font-family:Arial,sans-serif;font-size:11pt;line-height:1.4;white-space:pre-wrap;margin:0}'
       'img{display:block;max-width:100%;max-height:8.5in;margin:2pt 0 6pt;border:1px solid #999}.shot{break-inside:avoid;white-space:normal}'
       '@page{size:Letter;margin:0.75in}</style></head><body>' + "\n".join(body) + "</body></html>")

with tempfile.TemporaryDirectory() as d:
    page = Path(d) / "answers.html"
    page.write_text(doc, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--user-data-dir={Path(d) / 'profile'}",
                    f"--print-to-pdf={OUT}", page.as_uri()], check=True, capture_output=True, timeout=120)
print(f"wrote {OUT}")
