# SkillBit Challenge #2

**Due:** Tue · **20 pts** · one PDF upload, **one attempt**

## Task

1. **Floating**: https://app.skillbit.com/challenges/13163 (10 pts)
2. **64 Types of Candy**: https://app.skillbit.com/challenges/13128 (10 pts)

## Submission (one PDF, clearly labeled screenshots per challenge)

- **Accepted answer:** screenshot of the flag submitted and accepted.
- **Proof of process:** tools, commands, intermediate outputs.

Rubric per challenge: 10 = flag + process · 5 = missing one · 0 = missing both.

Each page: title, accepted answer, then process. Screenshot names: `sb2-c1-NN-<what>.png` (Floating), `sb2-c2-NN-<what>.png` (Candy).

## 1. Floating

- Each number is an IEEE754 32-bit float. Its 4 raw bytes are 4 ASCII characters of the flag.
- Python: `struct.pack(">f", float(n))` per number (big-endian), join, `.decode()`.
- 9 numbers × 4 bytes = 36 characters. `<f` (little-endian) gives garbage.

### Flag

`MetaCTF{fl04t1ng_thr0ugh_cyb3r5p4c3}`: accepted 10/6/2026 1:52 PM (1 attempt).

## 2. 64 Types of Candy

- Title hint "64" plus the tags point to Base64, which is an encoding with no key.
- Charset `A-Za-z0-9+/`, length a multiple of 4. `TWV0YUNURn` always decodes to `MetaCTF{`.
- WSL: `echo '<string>' | base64 -d; echo`

### Flag

`MetaCTF{l37s_g0_w1th_d4rk_ch0c0l4t3}`: accepted 10/6/2026 1:46 PM (1 attempt).

## Submission

`sb2-screenshots.pdf` (2 pages, built by `make_pdf.py` from `screenshots/`).

**Score:** 20/20 · **Topics:** IEEE-754 floats, Base64 · Canvas text: [`handout.md`](handout.md)
