# CY 2550: Foundations of Cybersecurity

<div align="center">
  <img src="assets/banner.png" width="500" style="background-color: white;">
  <br><br>
  <h2>Foundations of Cybersecurity</h2>
  <p><strong>4 Credit Hours | Khoury College of Computer Science</strong></p>

  ![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white)
  ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
  ![Linux](https://img.shields.io/badge/Ubuntu-E95420?logo=ubuntu&logoColor=white)
  ![LaTeX](https://img.shields.io/badge/LaTeX-008080?logo=latex&logoColor=white)
</div>

## 📚 Course Overview

**CY 2550** surveys foundational security principles for information systems, covering workstation, system, and communications security. Addresses legal, ethical, and human factors in cybersecurity while examining how to distinguish between laws and ethics. Students gain practical experience using software tools to analyze computer systems and networks, learning how data flows and identifying potential vulnerabilities. Also explores security methods, controls, procedures, cybercrime economics, criminal procedure, and forensics principles.

## 📋 Course Details

| Category | Information |
| :-- | :-- |
| **Semester** | Fall 2026 |
| **Instructors** | Prof. Sakib Miazi, Prof. Hsiao An (Justin) Wang |
| **Grade Earned** | [In progress](GRADES.md) |
| **Languages / Tools** | Bash, Python, OpenSSL, GPG, hashcat, CyberChef, Ubuntu VM (VirtualBox), Gradescope |
| **Textbook** | None required; recommended reading *Ghost in the Wires* and *Countdown to Zero Day* |

## ✨ Highlights

- [**P3 Password Cracking**](Projects/P03-password-cracking/): cracked 45 per-student MD5 hashes plus an extra-credit set (SHA-1/256/512, bcrypt) with hashcat, custom wordlists and rules, and replaced insecure storage with bcrypt.
- [**P2 Cryptography**](Projects/P02-cryptography/): AES ECB vs CBC leakage, HMAC vs plain hashes, GPG signing/encryption and SSH keys, plus a fixed crypto implementation.
- [**P4 Discretionary Access Control**](Projects/P04-dac/): 15 privilege-escalation levels covering permission bits, setuid, PATH and cron-job hijacking, and sudo rules.
- [**P6 Social Engineering**](Projects/P06-social-engineering/): elicited fictional personal data from three chatbot "targets" using rapport and pretexting.
- [**CTF**](CTF/): seven SkillBit/MetaCTF challenge sets and OWASP Juice Shop web exploits (XSS, SQL injection), all for extra credit.

## 🗂️ Repository Structure

| Folder | Contents |
| :-- | :-- |
| [`Syllabus/`](Syllabus/) | Course syllabus (summary and redacted PDF) |
| [`Lectures/`](Lectures/) | Lecture slides from Canvas (Weeks 1-12, case study) |
| [`Notes/`](Notes/) | Unix basics notebook and the VM setup log |
| [`Projects/`](Projects/) | `P00`-`P06`: handout, submission, screenshots and working files for each project |
| [`Practicals/`](Practicals/) | `PR01`-`PR05`: proctored in-class labs (handouts, cheat sheets, practice files) |
| [`Quizzes/`](Quizzes/) | `Q01`-`Q03`: quiz notes and summaries |
| [`Exams/`](Exams/) | Midterm instructions and notes sheet |
| [`CTF/`](CTF/) | SkillBit challenges `SB00`-`SB06` and Juice Shop I (extra credit) |
| [`ExtraCredit/`](ExtraCredit/) | In-class phishing exercise |
| [`tools/`](tools/) | `make_grades.py`, which renders [`GRADES.md`](GRADES.md) from [`grades.csv`](grades.csv) |
| [`SETUP.md`](SETUP.md) | How to rebuild the course VM on any machine (ISOs and VM disks are not tracked) |

## 📝 Assignments

Scores are in [GRADES.md](GRADES.md).

| Item | Topic | Folder |
| :-- | :-- | :-- |
| System Setup | Ubuntu VM, GitHub | [P00-system-setup](Projects/P00-system-setup/) |
| Project 0: Bicycle World | Linux shell basics, git | [P00-bicycle-world](Projects/P00-bicycle-world/) |
| Project 1: Bandit Game | Linux CLI wargame, ssh, scp | [P01-bandit](Projects/P01-bandit/) |
| Project 2: Cryptography | OpenSSL, HMAC, GPG, SSH keys | [P02-cryptography](Projects/P02-cryptography/) |
| Project 3: Password Cracking | hashcat, salting, bcrypt | [P03-password-cracking](Projects/P03-password-cracking/) |
| Project 4: Discretionary Access Control | Unix permissions, privilege escalation | [P04-dac](Projects/P04-dac/) |
| Project 5: Exploits Challenge | Web exploits | in progress (due 2026-12-13) |
| Project 6: Social Engineering | Elicitation, pretexting | [P06-social-engineering](Projects/P06-social-engineering/) |
| Practical 1 | Linux | [PR01-linux](Practicals/PR01-linux/) |
| Practical 2 | Cryptography | [PR02-cryptography](Practicals/PR02-cryptography/) |
| Practical 3 | Password cracking | [PR03-password-cracking](Practicals/PR03-password-cracking/) |
| Practical 4 | Access control | [PR04-access-control](Practicals/PR04-access-control/) |
| Practical 5 | Email forensics | [PR05-email-forensics](Practicals/PR05-email-forensics/) |
| Quiz 1 | Cryptography | [Q01-cryptography](Quizzes/Q01-cryptography/) |
| Quiz 2 | Authentication | [Q02-authentication](Quizzes/Q02-authentication/) |
| Quiz 3 | Social engineering | [Q03-social-engineering](Quizzes/Q03-social-engineering/) |
| Midterm | History through access control | [Midterm](Exams/Midterm/) |
| SkillBit #0-#6 | CTF challenges | [CTF/](CTF/) |
| Juice Shop I | Web exploits | [JuiceShop-I](CTF/JuiceShop-I/) |
| In-Class Exercise: Phishing | Social engineering | [phishing-exercise](ExtraCredit/phishing-exercise/) |

---

<div align="center">
  <p><em>© Vignesh Saravanakumar 2026 | Northeastern University</em></p>
</div>
