"""Build cheatsheet.html (body text in content.html + SVG diagrams) -> cheatsheet.pdf.
All diagram text is Arial 16px = 12pt; SVGs are drawn 1:1 so nothing is scaled down."""
import pathlib, re, subprocess

HERE = pathlib.Path(__file__).parent
W = 720  # usable page width in px at 96 dpi (8.5in - 2*0.5in = 7.5in)


# ---------- svg helpers ----------
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, anchor="middle", bold=False, italic=False):
    st = (' font-weight="bold"' if bold else "") + (' font-style="italic"' if italic else "")
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}"{st}>{esc(s)}</text>'


def box(x, y, w, h, lines, fill="#fff", bold_first=False, dash=False):
    d = ' stroke-dasharray="5,3"' if dash else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="#000" stroke-width="1.5"{d}/>']
    n = len(lines)
    y0 = y + h / 2 - (n - 1) * 9.5 + 5.5
    for i, ln in enumerate(lines):
        out.append(text(x + w / 2, y0 + i * 19, ln, bold=(bold_first and i == 0)))
    return "".join(out)


def arrow(x1, y1, x2, y2, label=None, dash=False, ly=-6, lx=None, anchor="middle"):
    d = ' stroke-dasharray="6,4"' if dash else ""
    out = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.6" marker-end="url(#ah)"{d}/>'
    if label:
        out += text(lx if lx is not None else (x1 + x2) / 2, min(y1, y2) + ly, label, anchor=anchor)
    return out


def poly(points, dash=False):
    d = ' stroke-dasharray="6,4"' if dash else ""
    pts = " ".join(f"{x},{y}" for x, y in points)
    return f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="1.6" marker-end="url(#ah)"{d}/>'


def xor(cx, cy, r=11):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#000" stroke-width="1.6"/>'
            f'<line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="#000" stroke-width="1.6"/>'
            f'<line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="#000" stroke-width="1.6"/>')


def svg(h, body, cap=None):
    s = (f'<svg width="{W}" height="{h}" viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg">'
         '<defs><marker id="ah" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto">'
         '<path d="M0,0 L10,4 L0,8 z" fill="#000"/></marker></defs>' + body + "</svg>")
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'<figure>{s}{c}</figure>'


G = "#e6e6e6"  # light grey fill (prints fine in B/W)

# ---------- diagrams ----------
def d_aes():
    b = []
    b.append(text(360, 16, "Shared secret key K (AES: 128 / 192 / 256 bits) — both sides must already have it", bold=True))
    b.append(box(0, 55, 110, 50, ["Alice", "M (plaintext)"], bold_first=True))
    b.append(arrow(110, 80, 140, 80))
    b.append(box(140, 55, 130, 50, ["AES Encrypt", "with K"], fill=G))
    b.append(arrow(270, 80, 300, 80))
    b.append(box(300, 55, 120, 50, ["C = E_K(M)", "ciphertext"]))
    b.append(arrow(420, 80, 450, 80))
    b.append(box(450, 55, 130, 50, ["AES Decrypt", "with K"], fill=G))
    b.append(arrow(580, 80, 610, 80))
    b.append(box(610, 55, 110, 50, ["Bob", "M = D_K(C)"], bold_first=True))
    b.append(arrow(205, 24, 205, 54)); b.append(arrow(515, 24, 515, 54))
    b.append(box(215, 135, 290, 50, ["Eve (passive) copies C", "no K → learns nothing"], dash=True))
    b.append(arrow(360, 134, 360, 107, dash=True))
    return svg(190, "".join(b))


def d_aes_rounds():
    b = []
    b.append(box(0, 20, 95, 46, ["128-bit", "P block"]))
    b.append(arrow(95, 43, 115, 43))
    xs = [(115, "SubBytes"), (245, "ShiftRows"), (375, "MixColumns"), (505, "AddRoundKey")]
    b.append(f'<rect x="110" y="8" width="510" height="70" rx="6" fill="none" stroke="#000" stroke-dasharray="4,3"/>')
    for i, (x, lab) in enumerate(xs):
        b.append(box(x, 20, 112, 46, [lab], fill=G))
        if i < 3:
            b.append(arrow(x + 112, 43, x + 130, 43))
    b.append(arrow(620, 43, 640, 43))
    b.append(box(640, 20, 80, 46, ["128-bit", "C block"]))
    b.append(text(365, 100, "one round × 10/12/14 (128/192/256-bit key). Beyond slides.", italic=True))
    return svg(110, "".join(b))


def d_modes():
    b = []
    b.append(text(170, 16, "ECB: every block alone", bold=True))
    for i in range(3):
        x = 10 + i * 112
        b.append(box(x, 28, 96, 30, [f"P{i+1}"]))
        b.append(arrow(x + 48, 58, x + 48, 80))
        b.append(box(x, 80, 96, 30, ["AES_K"], fill=G))
        b.append(arrow(x + 48, 110, x + 48, 132))
        b.append(box(x, 132, 96, 30, [f"C{i+1}"]))
    b.append(text(170, 186, "P1 = P2  →  C1 = C2"))
    b.append(text(170, 206, "deterministic: patterns leak"))
    b.append('<line x1="352" y1="5" x2="352" y2="210" stroke="#000" stroke-dasharray="3,3"/>')
    b.append(text(545, 16, "CBC: Ci = AES_K(Pi XOR C(i−1)), C0 = IV", bold=True))
    for i in range(3):
        x = 405 + i * 107
        cx = x + 45
        b.append(box(x, 28, 90, 30, [f"P{i+1}"]))
        b.append(arrow(cx, 58, cx, 72))
        b.append(xor(cx, 84))
        b.append(arrow(cx, 95, cx, 108))
        b.append(box(x, 108, 90, 30, ["AES_K"], fill=G))
        b.append(arrow(cx, 138, cx, 152))
        b.append(box(x, 152, 90, 30, [f"C{i+1}"]))
        if i < 2:
            b.append(poly([(x + 90, 167), (x + 99, 167), (x + 99, 84), (cx + 107 - 12, 84)]))
    b.append(box(362, 70, 32, 28, ["IV"], fill=G))
    b.append(arrow(394, 84, 438, 84))
    b.append(text(545, 206, "random IV (not secret) → same P, different C"))
    return svg(214, "".join(b))


def d_dh():
    b = []
    b.append(text(110, 18, "Alice", bold=True)); b.append(text(360, 18, "Eve sees everything public", bold=True))
    b.append(text(610, 18, "Bob", bold=True))
    b.append(box(255, 30, 210, 30, ["Public: g = 5, p = 23"], fill=G))
    b.append(text(110, 52, "secret a = 6")); b.append(text(610, 52, "secret b = 15"))
    b.append(text(110, 82, "A = 5⁶ mod 23 = 8")); b.append(text(610, 82, "B = 5¹⁵ mod 23 = 19"))
    b.append(arrow(190, 110, 530, 110, "sends A = 8  →"))
    b.append(arrow(530, 140, 190, 140, "←  sends B = 19", ly=-6))
    b.append(box(0, 160, 220, 46, ["K = B^a mod p", "= 19⁶ mod 23 = 2"], fill=G))
    b.append(box(500, 160, 220, 46, ["K = A^b mod p", "= 8¹⁵ mod 23 = 2"], fill=G))
    b.append(box(240, 160, 240, 46, ["Eve: 5^a mod 23 = 8, a = ?", "(discrete log: hard)"], dash=True))
    b.append(text(360, 232, "Both get g^(ab) mod p = 5^90 mod 23 = 2. The secret numbers a, b never travel."))
    return svg(240, "".join(b))


def d_hybrid():
    b = []
    b.append(text(150, 16, "Alice (has P_bob)", bold=True)); b.append(text(575, 16, "Bob (has S_bob)", bold=True))
    # Alice
    b.append(box(0, 30, 90, 40, ["random K"])); b.append(arrow(90, 50, 110, 50))
    b.append(box(110, 30, 135, 40, ["RSA with P_bob"], fill=G)); b.append(arrow(245, 50, 265, 50))
    b.append(box(265, 30, 50, 40, ["C2"]))
    b.append(box(0, 100, 90, 40, ["M (big)"])); b.append(arrow(90, 120, 110, 120))
    b.append(box(110, 100, 135, 40, ["AES with K"], fill=G)); b.append(arrow(245, 120, 265, 120))
    b.append(box(265, 100, 50, 40, ["C1"]))
    b.append(arrow(45, 70, 160, 99, dash=True))
    # network
    b.append(arrow(315, 50, 405, 50, "send"))
    b.append(arrow(315, 120, 405, 120, "send"))
    b.append(text(360, 168, "Eve copies C1, C2; no S_bob → no K → no M"))
    # Bob
    b.append(box(405, 30, 50, 40, ["C2"])); b.append(arrow(455, 50, 475, 50))
    b.append(box(475, 30, 145, 40, ["RSA with S_bob"], fill=G)); b.append(arrow(620, 50, 640, 50))
    b.append(box(640, 30, 80, 40, ["K"]))
    b.append(box(405, 100, 50, 40, ["C1"])); b.append(arrow(455, 120, 475, 120))
    b.append(box(475, 100, 145, 40, ["AES with K"], fill=G)); b.append(arrow(620, 120, 640, 120))
    b.append(box(640, 100, 80, 40, ["M"]))
    b.append(arrow(680, 70, 560, 99, dash=True))
    return svg(178, "".join(b),
               None)


def d_mitm():
    b = []
    xs = {"Bob": 90, "Mallory": 360, "Alice": 630}
    for name, x in xs.items():
        b.append(box(x - 70, 0, 140, 30, [name], fill=G, bold_first=True))
        b.append(f'<line x1="{x}" y1="30" x2="{x}" y2="232" stroke="#000" stroke-dasharray="3,4"/>')
    B, M, A = xs["Bob"], xs["Mallory"], xs["Alice"]
    b.append(arrow(B, 56, A, 56, "1. Bob: “send me your public key”"))
    b.append(arrow(A, 90, M, 90, "2. P_alice (Mallory keeps it)"))
    b.append(arrow(M, 124, B, 124, "3. P_mal, labelled “Alice's key”"))
    b.append(arrow(B, 158, M, 158, "4. AES(K, M) + RSA(P_mal, K)"))
    b.append(box(M - 165, 168, 330, 28, ["5. S_mal → K → reads / edits M"], dash=True))
    b.append(arrow(M, 222, A, 222, "6. AES(K, M′) + RSA(P_alice, K)"))
    b.append(text(A, 248, "7. Alice decrypts normally,", anchor="middle"))
    b.append(text(A - 20, 266, "notices nothing", anchor="middle"))
    return svg(272, "".join(b),
               "All of C, I, A lost. The gap: “a valid public key” ≠ “<b>Alice's</b> public key.”")


def d_pki():
    b = []
    b.append(box(0, 10, 200, 66, ["Root CA (Verisign)", "self-signed; P_Verisign is", "in OS/browser trust store"], fill=G, bold_first=True))
    b.append(arrow(200, 43, 260, 43, "signs", ly=-6))
    b.append(box(260, 10, 200, 66, ["Intermediate CA", "(GoDaddy) cert", "signed by Verisign"], bold_first=True))
    b.append(arrow(460, 43, 520, 43, "signs", ly=-6))
    b.append(box(520, 10, 200, 66, ["Server cert (bofa.com)", "holds P_BofA,", "signed by GoDaddy"], bold_first=True))
    b.append(arrow(610, 92, 110, 92))
    b.append(text(360, 112, "Browser verifies backwards: each signature with the issuer's public key, until a trusted root"))
    # CSR flow
    b.append(text(360, 146, "Getting a certificate (CSR flow)", bold=True))
    steps = [["1. Site makes", "keypair P, S"], ["2. CSR: name,", "details, P_site"], ["3. CA verifies you", "control the domain"],
             ["4. CA signs cert", "with S_CA"]]
    for i, s in enumerate(steps):
        x = i * 185
        b.append(box(x, 158, 165, 48, s))
        if i < 3:
            b.append(arrow(x + 165, 182, x + 185, 182))
    return svg(212, "".join(b))


def d_tls():
    b = []
    C, S = 70, 650
    b.append(box(C - 65, 0, 130, 30, ["Client"], fill=G, bold_first=True))
    b.append(box(S - 65, 0, 130, 30, ["Server (BofA)"], fill=G, bold_first=True))
    b.append(f'<line x1="{C}" y1="30" x2="{C}" y2="290" stroke="#000" stroke-dasharray="3,4"/>')
    b.append(f'<line x1="{S}" y1="30" x2="{S}" y2="290" stroke="#000" stroke-dasharray="3,4"/>')
    msgs = [
        (C, S, "ClientHello(version, cipher prefs, nonce_c)"),
        (S, C, "ServerHello(version, chosen prefs, nonce_s)"),
        (S, C, "Certificates(C_BofA, C_Verisign)  — the chain"),
        (S, C, "ServerHelloDone"),
        (C, S, "ClientKeyExchange( E_P_BofA(PreMasterKey) )"),
    ]
    y = 56
    for a, z, lab in msgs:
        b.append(arrow(a, y, z, y, lab)); y += 29
    b.append(box(C + 40, y - 18, S - C - 80, 30, ["both derive session key K from PreMasterKey (+ nonces)"], dash=True))
    y += 38
    b.append(arrow(C, y, S, y, "ChangeCipherSpec, E_K(Finished)")); y += 29
    b.append(arrow(S, y, C, y, "ChangeCipherSpec, E_K(Finished)")); y += 26
    b.append(box(C + 40, y - 10, S - C - 80, 30, ["application data (HTTP) encrypted with symmetric K"], fill=G))
    return svg(y + 26, "".join(b))


DIAGRAMS = {"AES": d_aes, "AESROUNDS": d_aes_rounds, "MODES": d_modes, "DH": d_dh, "HYBRID": d_hybrid,
            "MITM": d_mitm, "PKI": d_pki, "TLS": d_tls}

html = (HERE / "content.html").read_text(encoding="utf-8")
html = re.sub(r"<!--D:(\w+)-->", lambda m: DIAGRAMS[m.group(1)](), html)
(HERE / "cheatsheet.html").write_text(html, encoding="utf-8")

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={HERE / 'cheatsheet.pdf'}", (HERE / "cheatsheet.html").as_uri()],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("built", HERE / "cheatsheet.pdf")
