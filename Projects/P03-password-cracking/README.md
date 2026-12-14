# P3 — Password Cracking
**Due:** 2026-10-23 · **Score:** 110/110 (50/50 cracking + 60/60 written) · **Topics:** Hash identification, rainbow tables and salting, hashcat/John, wordlists and rules, bcrypt

Crack 45 per-student password hashes (MD5, SHA-1/256/512 and crypt formats) with hashcat using the course
wordlist plus custom rule-based and targeted wordlists, see first-hand why salts defeat rainbow tables,
replace insecure password storage with bcrypt (`fixed_storage.py`), and write a reflection on methodology,
benchmarking and password policy. Extra credit cracked an additional hash set. The cracked passwords belong
to fictional users generated for the assignment.

| File | What it is |
|---|---|
| [`handout.md`](handout.md) | Assignment text copied from Canvas |
| [`handout/DIRECTIONS.md`](handout/DIRECTIONS.md) | Plain-language summary of the directions |
| [`handout/`](handout/) | Course-provided `salted.txt`, `unsalted.txt` and a figure from the handout |
| [`submission/`](submission/) | Submitted files: `cracked.txt`, `extra_cracked.txt`, `fixed_storage.py`, `email.txt`, `reflection.pdf` |
| [`work/`](work/) | Hash files split by type, custom wordlists (`*_wordlist.txt`) and the course wordlist `wordlist.txt` (~48 MB, xato-net 10M) |
