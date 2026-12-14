# Practical 3

> Copied from Canvas (CY 2550, Fall 2026). Course-staff text; links point to the original Canvas/course resources.

## Canvas assignment: Practical 03

Due: 2026-10-27 · Points: 13.0 · [Canvas link](https://northeastern.instructure.com/courses/261778/assignments/3534268)

**CY2550 — PRACTICAL 3B: THE CIPHER LAB13 points · 40 minutes**

Server IP: 10.201.9.36

Find your passwords from here: [all-slips.txt](https://northeastern.instructure.com/courses/261778/files/44895908) <!-- per-student practical login slips (other students' credentials; not included) -->

Here is the wordlist we used to create hashes: [rockyou.txt](https://northeastern.instructure.com/courses/261778/files/44897098) <!-- rockyou.txt wordlist (140 MB; not included, too large for GitHub) -->

Here is the best66 rule, if you are using hashcat: [best66.rule](handout/best66.rule)

Welcome to the Cipher Lab. You have 35 minutes to work through two short exercises: first you'll identify a handful of password hashes by sight, then you'll crack one and use the plaintext to open an encrypted vault.

Everything you need is already installed on the lab server. Your working directory is ~/practical3b/, and you write your answers into ~/practical3b/answers.txt.

**PART A — FORMAT TRIAGE**
6 points · roughly 20 minutes

The directory ~/practical3b/triage/ holds six hash files named hash-01 through hash-06. Each file contains one password hash. No two files share the same format.

Use this cheat sheet to identify each one by eye:

 raw MD5 32 hex characters, no prefix
 SHA-1 40 hex characters, no prefix
 SHA-256 64 hex characters, no prefix
 bcrypt starts with $2b$12$, 60 characters total
 MD5-crypt starts with $1$, salted
 SHA-512-crypt starts with $6$, salted

Q1. Raw MD5 (1 pt)

Which hash file contains a raw MD5 digest? Answer with just the filename, e.g. hash-03.

Q2. Salted formats (1 pt)

Two of the six hash files use a salt. Give both filenames, separated by a space, in any order. Example answer: hash-02 hash-05

Q3_cost. Meaning of the bcrypt work factor (1 pt)

The bcrypt hash in your triage/ directory starts with $2b$12$. What does the 12 represent in bcrypt? One or two words. Keyword match accepted (e.g. "cost factor", "work factor", "rounds").

Q3_direction. Effect of raising the work factor (1 pt)

If a defender increased that value from 12 to 14, would cracking the same password become faster or slower?

Q4. Slowest to crack (1 pt)

Which of your six hash files would take the longest wall-clock time to crack on a modern GPU? Answer with just the filename.

Q5. Speed ratio (1 pt)

A modern GPU can test about 10 billion raw MD5 hashes per second, but only about 500 bcrypt hashes per second.

Approximately how many MILLION times faster is cracking raw MD5 compared to bcrypt?

Give a single whole number. For example, if the answer were "5 million times faster", write 5. Your answer counts as correct if it is within a few of the exact value.

Q6. Hash identifier for Part B (1 pt)

When cracking a raw SHA-1 hash, you have to tell your tool which hash format to look for.

- If you plan to use hashcat, what mode number (-m) do you use?
- If you plan to use john, what --format name do you use?

Either answer is accepted. Write just the number (e.g. 100) or just the format name (e.g. raw-sha1). **This is the same identifier you'll need in Part B.PART B — CRACK AND PROVE**
7 points · roughly 20 minutes

The directory ~/practical3b/crack/ contains two files:

 target.hash the hash of the password that locks the vault
 vault.zip the vault itself, encrypted with that password

Your goal is to recover the plaintext password from the hash, use it to unlock the zip, and read a token out of the file inside.

Step 1 — Identify the hash format

 cat ~/practical3b/crack/target.hash

Count the characters and check for a prefix to work out which format it is. Your answer to Q6 above gives you the hashcat mode number or the john --format name.

Step 2 — Crack the hash

Pick either tool. In the commands below, replace <MODE> (hashcat) or <FORMAT> (john) with your answer to Q6.

Running the cracking algorithm on the server will be very slow (? ;))

**Option A — hashcat:**

 cd ~/practical3b/crack

 hashcat -m <MODE> -a 0 target.hash **/path/to/wordlists/rockyou.txt** \
 -r **/path/to/rules/best66.rule
**
* For example:*
* hashcat -m 100 -a 0 target.hash /usr/share/wordlists/rockyou.txt \*
* -r /usr/share/hashcat/rules/best66.rule*

 **To see the result:**
 hashcat -m <MODE> target.hash --show

If best66.rule isn't on the machine, try best64.rule — the file was renamed in hashcat 7.

**Option B — John the Ripper:**

 cd ~/practical3b/crack

 john --format=<FORMAT> --wordlist=/**path/to/wordlists/rockyou.txt** \
 --rules=Best64 target.hash

 *For example:*
* john --format=raw-sha1 --wordlist=/usr/share/wordlists/rockyou.txt \*
* --rules=Best64 target.hash*

 **To see the result:**
 john --show --format=<FORMAT> target.hash

The password is not a plain dictionary word — it's a common word with a small mutation (a capital letter, a trailing digit or two, a punctuation mark). That's why both commands pass a rules file.

Note: if your cracker reports "All hashes found as potfile entries" or something similar, that's a success — skip straight to the --show command.

Step 3 — Open the vault

The crack/ folder is read-only, so extract into your home directory instead:

 unzip -P CRACKED_PASSWORD ~/practical3b/crack/vault.zip -d ~
 cat ~/token.txt

Replace CRACKED_PASSWORD with the plaintext you recovered. You'll see a short file with a line that begins "CIPHER LAB TOKEN:" followed by 16 hex characters.

**B1. The cracked password (3 pts)**

Submit the plaintext you recovered from target.hash.

IMPORTANT: B1 is graded by SHA-1, which is case-sensitive. Copy the plaintext exactly as the cracker printed it. "lantern123" and "Lantern123" are different answers.

**B2. The vault token (4 pts)**

Submit the value from inside token.txt. That's 16 hexadecimal characters only — not the "CIPHER LAB TOKEN:" label, not any surrounding whitespace.

ANSWER FORMAT

Write your answers into ~/practical3b/answers.txt, one per line, like this:

 Q1: hash-03
 Q2: hash-02 hash-05
 Q3_cost: two words
 Q3_direction: slower
 Q4: hash-01
 Q5: 20
 Q6: 100
 B1: lantern123
 B2: 0123456789abcdef

Notes on how your answers are read:

- For Part A (Q1 through Q6), capitalisation and surrounding spaces don't matter.
- For Q2, the order of the two filenames doesn't matter.
- For Q5, any value within ±25% of the correct answer is accepted.
- For Q6, either the hashcat mode number or the john format name is accepted.
- B1 is case-sensitive — the submission must match the plaintext exactly.

CHECK YOUR WORK

A self-check tool is installed. Run it as often as you like:

 **practical3b-check**

It verifies B1 by hashing your submitted plaintext and comparing it against target.hash, and checks your Part A answers against the stored key. It never changes your files, it never gives you the right answer, and you don't need to type sudo or a password — it's already set up to elevate itself.

Run it every few questions. It catches mistakes while there's still time to fix them.

FINISHING

Before you call it done:

 cat ~/practical3b/answers.txt

Make sure every line has something on it, run practical3b-check one last time, and you're done. The grader collects your answers automatically at the end of the session.

## Canvas page: a. Practical 03 Practice set

[Canvas link](https://northeastern.instructure.com/courses/261778/pages/a-practical-03-practice-set)

The practice server for practical 3 and 4 is now live on the server located at 10.201.8.150. you can find your login information here. Please let me know if you run into issues.

You can find your credentials to the server here: [all-creds.txt](https://northeastern.instructure.com/courses/261778/files/44763640) <!-- per-student practice-server credentials (not included) -->
