# P2 — Cryptography
**Due:** 2026-10-07 · **Score:** 120/100 (20/20 autograder + 100/80 PDF, incl. extra credit) · **Topics:** OpenSSL AES (ECB vs CBC), HMAC, GPG keys and signatures, SSH keys, encodings

Hands-on crypto with OpenSSL and GPG: encrypt and decrypt with AES, show why ECB leaks structure compared
with CBC, compare plain SHA-256 against HMAC for integrity, generate a GPG key pair, sign and encrypt
messages, set up an Ed25519 SSH key for GitHub, decode a set of encoding puzzles, and fix an insecure
crypto implementation (`fixed_crypto.py`). Extra credit decoded an additional cipher.

| File | What it is |
|---|---|
| [`handout.md`](handout.md) | Assignment text copied from Canvas |
| [`submission/answers.md`](submission/answers.md) | Written answers for Parts 1-3 |
| [`submission/puzzles.md`](submission/puzzles.md) | Encoding puzzle solutions (Part 6) |
| [`submission/fixed_crypto.py`](submission/fixed_crypto.py) | Corrected crypto implementation |
| `submission/message.gpg`, `submission/signed.sig` | GPG-encrypted message and detached signature deliverables |
| [`submission/project2-submission.pdf`](submission/project2-submission.pdf), [`project2-screenshots.pdf`](submission/project2-screenshots.pdf) | PDFs submitted to Gradescope |
| [`screenshots/`](screenshots/) | Screenshots 1-12 referenced by the answers |
| [`work/`](work/) | Working files: ciphertexts (`*.enc`, `pattern.*`), plaintexts, helper and PDF-build scripts, tests |
