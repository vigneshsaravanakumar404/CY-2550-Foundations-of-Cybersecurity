# Project 3: Password Cracking (CY2550)

**Canvas:** Project 3: Password Cracking (ID 3520960), 50 pts
**Written component:** Project 3: Password Cracking Written Component (ID 3529524), 60 pts
**Due:** 2026-10-23, 11:59 PM ET (Canvas timestamp 2026-10-24 03:59 UTC)

This is a plain-language summary of the assignment directions, written for local use.
Requirements that directly affect grading are kept.

## Part 1: Rainbow tables (warm-up)
- Open `unsalted.txt` (username:hash). Note repeated hashes (same password).
- Look up a few hashes on crackstation.net to see that unsalted MD5 falls to precomputed tables.
- Open `salted.txt` (username:hash:salt). Same passwords, but md5(password + salt). Try the same lookup and observe that it fails.

## Part 2: Cracking your hashes
- Download your `hashes.txt` (filename uses your Northeastern username). It has 45 MD5 hashes.
- Hashes are unique to you. Using another student's hashes gets 0.
- Tool: Hashcat (recommended) or John the Ripper, run on your native machine, not a VM.
- Use a wordlist (`xato-net-10-million-passwords.txt`) plus rules, and other attack modes as needed.
- Strategy notes from the directions: passwords mimic real user choices, so think about likely patterns first. If a run cracks nothing new in about 24 hours, change approach.
- Collaboration on cracking is not allowed. General strategy discussion is allowed.
- Output: `cracked.txt` with one password per line.

## Part 3: Secure password storage (code)
- Implement `hash_password(password) -> str` and `verify_password(password, stored_hash) -> bool` in `fixed_storage.py`.
- Use only the `bcrypt` or `argon2-cffi` library.
- Requirements: hash is not plaintext; verify returns True for the correct password and False otherwise; the salt is random (the library handles this).
- Write your own implementation. Do not paste the example from the handout. You must be able to explain each line.

## Part 4: Reflection (`reflection.pdf`)
- **Section A, attack methodology (12 pts):** Q1 order of hashcat attack modes and why; Q2 which mode cracked the most and what that says about user choices; Q3 which mode cracked the fewest and what structure resists it.
- **Section B, hash identification (8 pts):** Q4 what a failed dictionary crack on a 32-hex hash tells you, and your next identification steps; Q5 attack triage for 32-hex, 64-hex, and `$2b$12$` hashes, with algorithm and hashcat mode for each.
- **Section C, benchmarking (10 pts):** Q6 exact output of `hashcat -b -m 0` and `hashcat -b -m 3200` from your own machine, plus the MD5/bcrypt ratio; Q7 time to exhaust 26^8 lowercase passwords for MD5 and bcrypt, with full arithmetic.
- **Section D, rainbow tables and salting (10 pts):** Q8 what the shared hash in `unsalted.txt` implies, and why salting defeats rainbow tables; Q9 whether a salt stored with the hash still helps against an attacker with local hashcat, and what property limits speed; Q10 critique of "salted MD5 is secure" with numbers from Section C.
- **Section E, secure storage (10 pts):** Q12 which library you used and why it beats MD5, with numbers; Q13 whether two hashes of the same password match and how verify works without storing plaintext; Q14 two attacks from this project that beat plain MD5 but fail against your implementation.
- **Section F, password policy (10 pts):** Q15 a policy based on what you actually cracked: minimum length, character classes, dictionary blocklist (yes/no), which attack tier each rule defeats, and one usability cost.
- Answers must cite your own results. Made-up or estimated benchmark numbers get zero.

## Extra credit (up to 10 pts)
- `extra_hashes.txt` has 10 non-MD5 hashes. Identify the algorithm, then crack them.
- Output: `extra_cracked.txt`.
- Also answer the extra reflection questions.

## Required files
- `project3/cracked.txt`: passwords for your 45 hashes
- `project3/email.txt`: your Northeastern email in plaintext (not the `.shadow` form)
- `project3/fixed_storage.py`: Part 3 implementation
- `reflection.pdf`: Part 4 answers, uploaded to the Written Component on Canvas
- Optional: `project3/extra_cracked.txt`

## Points
- 45 pts: cracking the 45 required hashes
- 5 pts: fixed_storage.py
- 60 pts: reflection
- Up to 10 pts: extra credit

## Submission
- Work in `~/cy2550/project3` in your cy2550 GitHub repo.
- Copy `cracked.txt`, `email.txt`, and `fixed_storage.py` into it.
- Push to GitHub, then submit the repo on Gradescope.
- Check the Gradescope auto-grade output and fix anything unexpected.

## Leaderboard
- Gradescope shows a leaderboard of the top 10 by passwords cracked; the top 5 are visible.
- Top-5 students can DM a TA a screenshot for a shared hint. You need at least 5 cracked to be eligible.
- A pseudonym is allowed, but it must be verifiable as yours.

## Timing
- Cracking can take days. The directions say it is impossible to finish at the last minute.
