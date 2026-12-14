# Project 3: Password Cracking

> Copied from Canvas (CY 2550, Fall 2026). Course-staff text; links point to the original Canvas/course resources.

## Canvas assignment: Project 3: Password Cracking

Due: 2026-10-24 · Points: 50.0 · [Canvas link](https://northeastern.instructure.com/courses/261778/assignments/3520960)

### Overview

In this project, you will gain hands-on experience with cracking hashes and implementing secure hashing functions. This project consists of three main portions, detailed below. Many of the hashes found in each portion will be MD5 hashes, a hash type that was commonly used till it was deprecated due to security issues. We have decided to use MD5 hashes for this project as they are less time consuming to crack than other hashes. Even with MD5, cracking hashes in incredibly computationally intensive and will take a long time. **Start immediately,** as the necessary computations may take many days to complete, you will need much of the time provided to complete this assignment. While this project is relatively hands-off it is impossible to complete last minute because the hash cracking applications (Hashcat or John the Ripper) needs to be run long enough to actually crack the hashes.

### Setup

### **NUwave may block some of the resources below—please use a different network if you have trouble connecting.**

You will be running either [**John the Ripper**](https://www.openwall.com/john/doc/) or [**Hashcat**](https://hashcat.net/wiki/doku.php?id=hashcat) to crack your passwords. We generally recommend Hashcat, but it does have a steeper learning curve so you many use John the Ripper if you prefer.

##### **Installation InstructionsFor Windows:**

- **Hashcat:** Download the binaries from [Hashcat](https://hashcat.net/hashcat/) and extract them with [7-Zip](https://www.7-zip.org/). Run from PowerShell, within the `C:\hashcat` directory, with `.\hashcat64.exe [path_to_your_shadow_file]`.
- **John the Ripper: **Download the 7z, 64-bit binaries from [OpenWall](https://www.openwall.com/john/) and extract them with [7-Zip](https://www.7-zip.org/). Run from PowerShell, within the `C:\john-the-ripper-jumbo\run` directory, with `.\john.exe [path_to_your_shadow_file]`.

**For Mac:**

1. Install Homebrew: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`

2. Update Homebrew: `brew update`

3. Install your preferred tool: `brew install john-jumbo` or `brew install hashcat`

4. Launch your preferred tool for the first time by running: `john [path_to_your_shadow_file]` or `hashcat [path_to_your_shadow_file]`

##### **Installation Instructions**

For this project, download your files from [Class Github](https://github.com/cy2550repo/cy2550/tree/main/Project3). You will only need the file corresponding to your Northeastern username and all files within the `project4/` directory.

You will also need this: [xato-net-10-million-passwords.txt](https://northeastern.instructure.com/courses/261778/files/44556373) <!-- xato-net-10-million-passwords.txt; the same file is in work/wordlist.txt -->

### Part 1: Rainbow Tables

##### **Unsalted Hashes: [unsalted.txt](handout/unsalted.txt)**

Open `unsalted.txt`It contains 8 usernames and their respective hashes in the format `username:hash`. Skim the hash column. You can see some repeated values; this means these users have the same password, likely a common and weak one. Salting adds security to hashes by making them harder to brute-force. Salting a hash involves padding the hash with random data so that two hashes of the same inital password are unique due to the salt added. Salt is stored with its respective hash in a data base. Because these hashes are unsalted, they could be subject to a rainbow table attack, where a bad actor compares the collected hash to a precomputed set of hashes for common passwords. Therefore, if any of these passwords are not too obscure they should show up when we perform a rainbow table attack.

To try, take a hash from your file and put it into [crackstation.net](https://crackstation.net), a website that queries a rainbow table for the input hash.

##### **Salted Hashes: [salted.txt](handout/salted.txt)**

Now look at `salted.txt`, it contains the **same 8 accounts and the same passwords**, but each entry is `username:hash:salt`. Each password was hashed as `md5(password + salt)` with a unique random salt. Try looking up any hash from `salted.txt` on [crackstation.net](https://crackstation.net).

---

### Part 2: Cracking Hashes

***Do not use virtual machines (VMs) to complete this section of the project — use your native computer for password cracking.***

##### **Overview**

Linux systems store hashed passwords in crypt format in the `/etc/shadow` file. In fact, if you have `sudo` access, you can view this file on your own system *(do not attempt this on Khoury College Linux machines!!). *In this project, we will mimic cracking a "leaked" shadow file.  Your `hashes.txt` file consists 45 MD5 hashes in the same `username:hash` format as before. **Your hashes are unique to you, attempting to submit the hashes of another student will result in a 0.** A variety of password generation methods were used to create the passwords for the hashes, you must figure out effective strategies to obtain the original password for all hashes.

##### **Cracking Approaches**

As you will learn in this assignment, no single approach can successfully crack hashes. As mentioned before, the hashes you have been given were generated in a variety of way, meaning you will need to augment your cracking techniques as you progress in this assignment. Some hashes will require a dictionary attack, others need a rule set to be applied, a few require brute forcing, and some may require something else. Although collaboration is not allowed on cracking, you may discuss general cracking strategies.

##### **Other Tips**

-  If you have a GPU available, use it for faster cracking. If you do not, that is nothing to worry about.

-  Experiment! But also give your experiments time to run. Once you reach the harder passwords, the general rule of thumb is to run your command and if you do not have any additional passwords cracked within 24 hours, try something else.

-  The passwords are based on what real users might set as their password. Before you try writing any custom rules, think about what these passwords could possibly be.

- You will need to use a rule file to help you with this assignment; find applicable and available rules of cracking to experiment with.

### Part 3: Secure Password Storage

The Python script `fixed_storage.py` contains two unimplemented functions:

```
def hash_password(password: str) -> str:
    """Return a secure hash of password suitable for database storage."""
    # TODO
    raise NotImplementedError

def verify_password(password: str, stored_hash: str) -> bool:
    """Return True if password matches stored_hash, False otherwise."""
    # TODO
    raise NotImplementedError

```

Implement both functions using **bcrypt** or **argon2-cffi **so that you can generate and verify hashes securely. You may use only the bcrypt and argon2-ffi libraries in your submission.
Your objective is to ensure that the hash_password(password) function returns a string that is
1. Not the plaintext password
2. Can be passed back to verify_password to verify future logins
3. Includes a random salt (both bcrypt and argon2 handle this automatically)
Additionally, your verify_password(password, stored_hash) must:
1. return Truye if password produces stored_hash
2. return False for any other output.

An example of the implementation may look similar to the following, **BUT DO NOT COPY THIS VERBATIM; IMPLEMENT YOUR OWN! IF YOU COPY IN VERBATIM YOU WILL GET 0 FOR THIS SECTION. YOU NEED TO UNDERSTAND WHAT EACH LINE DOES AND EXPLAIN IT IN THE WRITTEN SECTION OF THE ASSIGNMENT.**
![image.png](handout/figure-1.png)

### Part 4: Reflection
You will answer all of the questions below and compile all of your answers in a file named `reflection.pdf`

#### Section A — Attack Methodology *(12 points)*

**Q1 (4 pts)** — Describe the order in which you ran hashcat attack modes and explain *why* that order makes sense. Do not just list what you ran — justify each step. Why did you run one mode before another? What information from an earlier run informed your next choice?

**Q2 (4 pts)** — Which attack mode cracked the most hashes in your set? Give the count. What does that tell you about how those passwords were chosen by the people who originally created them?

**Q3 (4 pts)** — Which mode cracked the fewest hashes? Give the count. What structure does a password need to have in order to resist that mode?

---

#### Section B — Hash Identification *(8 points)*

**Q4 (4 pts)** — Suppose two hashes in a file are both 32 lowercase hex characters. You run a dictionary attack with `-m 0` on one — it cracks immediately with the correct password. You run the same attack on the other with the same wordlist — no results, even though you know the correct password is in the wordlist. What does the failed crack tell you about the second hash? Walk through the exact next steps you would take to identify and crack it — what do you try, in what order, and what observation at each step confirms or rules out each hypothesis?

**Q5 (4 pts)** — You are a penetration tester who has just recovered a credential database dump. It contains hashes in three formats: 32-character hex strings, 64-character hex strings, and strings starting with `$2b$12$`. You have limited GPU time. Describe your attack triage: which format do you attack first, which last, and why? For each format, name the algorithm and the hashcat mode you would use. What does the order you chose reveal about the relationship between algorithm design and real-world attacker effort?

---

#### Section C — Benchmarking and Speed *(10 points)*

**Q6 (4 pts)** — Report the exact output from running:

```
hashcat -b -m 0      (MD5 benchmark)
hashcat -b -m 3200   (bcrypt benchmark)
```

Include the hash rate (H/s or MH/s) for both. Compute the ratio (MD5 speed ÷ bcrypt speed). Then explain in one or two sentences what that ratio means physically — what can an attacker do in a second with MD5 that they cannot do with bcrypt? Made-up or estimated numbers receive zero credit; this must come from running the commands on your own machine.

**Q7 (6 pts)** — Using your benchmark speeds from Q6:

- Calculate how long it would take to exhaustively try every possible 8-character all-lowercase password (keyspace = 26⁸) against an MD5 hash.
- Calculate the same for bcrypt.
- Show your full arithmetic for both: keyspace size, your hash rate, the division, and the resulting time with units.

---

#### Section D — Rainbow Tables and Salting *(10 points)*

**Q8 (4 pts)** — Revisit `unsalted.txt` from Part 1. Two users in that file share an identical hash.

- **(2 pts)** Without cracking anything, what can you conclude about those two user accounts? If an attacker cracks one of their passwords, what do they immediately learn about the other account — and what does this imply for an organization whose entire user table is stored without salts?
- **(2 pts)** Explain why a rainbow table attack is feasible against `unsalted.txt` but fails against `salted.txt`. Be specific: what would an attacker need to precompute to attack the salted version, and why is that computationally infeasible?

**Q9 (3 pts)** — An attacker steals a password database that stores hashes as `md5(password + random_salt)`. The salt is stored in the same database row as the hash. The attacker now has both the hash and the salt for every account.

- Does the salt still defeat rainbow table attacks in this scenario? Explain why or why not.
- Does the salt slow down the attacker who is now running hashcat locally with both the hash and the salt? Explain why or why not.
- What property of the hash *algorithm* — not the salt — is what actually limits how fast an attacker can work?

**Q10 (3 pts)** — A developer says: *"We added a unique random salt to all our MD5 hashes — `md5(password + salt)`. This defeats rainbow tables, so we're secure now."* What part of that claim is correct? What critical vulnerability remains? Using your numbers from Section C, estimate how long an attacker with your same hardware would need to brute-force a random 6-character all-lowercase password stored as salted MD5 versus bcrypt. Does the speed difference matter at this password length?

---

#### Section E — Secure Password Storage *(10 points)*

These questions ask you to explain the `fixed_storage.py` implementation you submitted. Answers should go beyond restating the code — explain the *why* behind each design decision.

**Q12 (3 pts)** — State which library you used (`bcrypt` or `argon2-cffi`) and answer both parts:

- Why is this a better choice for password storage than `hashlib.md5()`?
- Use your benchmark numbers from Section C to quantify the difference. "It's more secure" without a number earns no credit.

**Q13 (4 pts)** — How verification works without storing the plaintext:

- **(1 pt)** Open a Python shell and run `hash_password("samepassword")` twice. Are the two outputs identical? What does this tell you about how the salt is handled by the library?
- **(3 pts)** Walk through `verify_password(password, stored_hash)` step by step. What computation does it perform, and how does it decide whether to return `True` or `False`? Your explanation should make clear why the plaintext never needs to be stored in the database.

**Q14 (3 pts)** — An attacker steals your application's database and obtains the stored hashes produced by `hash_password()`. Identify two specific attacks from this project that would have succeeded against plain MD5 storage but fail against your `fixed_storage.py` implementation. For each attack, name it and explain in one sentence *why* your implementation defeats it.

---

#### Section F — Password Policy *(10 points)*

**Q15 (10 pts)** — Based on the passwords you actually cracked in this project, propose a specific password policy for a real organization. Address all five elements below — each earns credit only when tied to specific evidence from your cracking results:

1. **Minimum length** (2 pts) — give a specific number and cite which cracked passwords were below it
2. **Required character classes** (2 pts) — list them and connect each to an attack tier that succeeded because of weak character sets
3. **Dictionary blocklist** (2 pts) — yes or no; if yes, what goes on it and what attack does it defeat
4. **Attack resistance mapping** (2 pts) — for each policy rule, name the tier it defeats, or the tier that already resisted without it and why
5. **Usability cost** (2 pts) — name one specific inconvenience your policy creates for users and state whether the security benefit justifies it

###
Extra Credit

The file `extra_hashes.txt`contains 10 hashes that are **NOT** MD5. You need to determine the hashing algorithm that was used to generate them and then attempt to crack them. Your extra credit will be proportional to the number of bonus hashes you crack. In addition to cracking the hashes, you must answer the related questions from the reflection file to receive extra credit. Your cracked extra credit hashes should be located in `extra_cracked.txt`

### Grading

##### **To Receive Full Credit:**

- `project3/cracked.txt` – A file containing the passwords of your assigned users.
- `project3/email.txt` – A file containing your Northeastern email (*not including .shadow)* in plaintext.
- `project3/fixed_storage.py` - A file containing your fixed Python implementations for secure hashing and verification functions
- `reflection.pdf` - A file containing your responses to the reflection questions;** upload this to [Project 3: Password Cracking Written Component](https://northeastern.instructure.com/courses/261778/assignments/3529524)**

##### **To Receive Extra Credit:**

- `project3/extra_cracked.txt` - A file containing the passwords for the extra credit hashes.
- You must also answer the additional reflection questions

##### **Point Distribution**

- **45 **points for cracking **45** required hashes
- **5** points for implementing the methods in the Python file
- **60** points for answering reflection questions
- Up to **10** points for extra hashes and the corresponding additional reflection questions

### Submission Instructions

1. Clone your cy2550 repository on your native computer if you have not done this already.
2. Create a directory: `~/cy2550/project3`.
3. Copy `cracked.txt`, `email.txt`, and `fixed_storage.py` into `~/cy2550/project3`.

  1. Your `cracked.txt`(and `extra_cracked.txt` if applicable) file(s) must list each password on its own line:

    1.

      1.

```
crackedpassword1
crackedpassword2
crackedpassword3
```

4. Push your repository to GitHub.
5. Submit your repository to Gradescope.

  1. *Check the auto-graded output!!! Make sure it is what you expect!!! Fix it if not!!!*

### The Leaderboard — An Incentive to Start Early!

We have enabled Gradescope's leaderboard for this assignment. As you all submit, it will populate with the ten students who have cracked the most passwords. If you reach the top five on the leaderboard at any point during the assignment, please DM a TA a screenshot of your name on the leaderboard, and we will give you a hint on the project. The hint will be the same for all students: we will provide a hint based on your current progress and what you have done so far, as long as you explain it to us clearly.
A couple of notes:

- You must have cracked at least 5 passwords to be eligible for these hints (i.e., you cannot just be the first to submit with 0 passwords; you must actually start the assignment early)
- All students will be asked to provide their name for the leaderboard when submitting; you are free to use a pseudonym if you prefer, but please make sure we can verify it is you on the leaderboard if you send us a screenshot
- Only the top five students will be shown on the leaderboard. Please don't feel bad if this isn't you. You can complete the assignment without the hint, and your place in the class will not be shown publicly unless you are one of the top ten students.
