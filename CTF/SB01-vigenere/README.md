# SkillBit Challenge #1

**20 pts** · one PDF upload, **one attempt**

## Task

1. **¯\\\_(ツ)\_/¯**: Vigenère known-plaintext; "the flag is the decoding key" (10 pts)
2. **What's ROTten Into You?**: "windows even still uses it" (10 pts)

## Submission (one PDF, clearly labeled screenshots per challenge)

- **Accepted answer:** screenshot of the flag submitted and accepted.
- **Proof of process:** tools, commands, intermediate outputs.

Rubric per challenge: 10 = flag + process · 5 = missing one · 0 = missing both.

Screenshot names: `sb1-c1-NN-<what>.png`, `sb1-c2-NN-<what>.png`.

## 1. ¯\\\_(ツ)\_/¯

- Vigenère: `C = (P + K) mod 26`, so with known plaintext `K = (C - P) mod 26`.
- Python loop in the cmd REPL over the first sentence gave `ciphersarefun` repeating.
- `vigenere_kpa.py` does the full text (period 13) and checks by decrypting (`pt.txt`, `ct.txt`).

### Flag

`CIPHERSAREFUN`: accepted 9/30/2026 12:10 AM (1 attempt).

## 2. What's ROTten Into You?

- `ZrgnPGS{...}` → Caesar brute force of all 26 shifts; shift 13 (ROT13) gives `MetaCTF{`.
- Windows still uses ROT13 for program names in the UserAssist registry keys.

### Flag

`MetaCTF{why_d03s_w1nd0ws_5ti11_u53_r0t13}`: accepted 9/30/2026 12:20 AM (3 attempts).

## Submission

`sb1-screenshots.pdf` (2 pages, built by `make_pdf.py` from `screenshots/`).

**Score:** 20/20 · **Topics:** Vigenere known-plaintext attack, ROT ciphers · Canvas text: [`handout.md`](handout.md)
