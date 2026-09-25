# CY 2550: Foundations of Cybersecurity

<div align="center">
  <img src="image.png" width="500" style="background-color: white;">
  <br><br>
  <h2>Foundations of Cybersecurity</h2>
  <p><strong>4 Credit Hours | Khoury College of Computer Science</strong></p>
</div>

## 📚 Course Overview

**CY 2550** surveys foundational security principles for information systems, covering workstation, system, and communications security. Addresses legal, ethical, and human factors in cybersecurity while examining how to distinguish between laws and ethics. Students gain practical experience using software tools to analyze computer systems and networks, learning how data flows and identifying potential vulnerabilities. Also explores security methods, controls, procedures, cybercrime economics, criminal procedure, and forensics principles.

## 📋 Course Details

| Category                    | Information |
| :-------------------------- | :---------- |
| **Semester**                | Fall 2026 |
| **Grade Earned**            | In Progress |
| **Programming Language**    | Bash, Python |
| **Development Environment** | Ubuntu VM (VirtualBox), Gradescope |
| **Instructor**              | Prof. Sakib Miazi / Hsiao An (Justin) Wang |
| **Meeting Times**           | Tue 11:45–1:25, Thu 2:50–4:30 · EXP 203 |

## Start here on a new machine

**Read [SETUP.md](SETUP.md) first.** It has the platform matrix (Windows
x86-64, Windows ARM, Apple Silicon, Intel Mac), the exact Ubuntu image and
SHA256 checksums, the VM creation commands, and the two gotchas that waste the
most time. The ISO and VM disks are intentionally **not** in this repo — see
that file for how to re-obtain them.

Machine-specific history for the desktop is in
[notes/vm-setup.md](notes/vm-setup.md); per-project write-ups live under
`projects/`.

## Layout

| Folder        | Purpose                                                  |
|---------------|----------------------------------------------------------|
| `VMs/`        | Virtual machine disks and snapshots (the big consumer)   |
| `ISOs/`       | Installer images and course-provided `.ova` / `.vmdk`    |
| `projects/`   | Project 0–8 working dirs and git repos                   |
| `practicals/` | Practical prep, cheat sheets, command drills             |
| `notes/`      | Lecture notes                                            |
| `hw/`         | Homeworks; `hw/skillbit/challenge-NN/` for SkillBit work  |
| `ctf/`        | Other CTF work                                           |
| `tools/`      | Portable tools and scripts                               |
| `exams/`      | Midterm and final (live hacking + pentest report) prep   |

## Grade weights (what to prioritize)

- **Practicals / in-class labs — 30%** ← proctored, in person, no makeups
- Projects — 40% total (P0 2%, P1 2%, P2 4%, P3 5%, P4 5%, P5 5%, P6 6%, P7 6%, P8 5%)
- Midterm 10% · Final 10% · Quizzes 5% · Participation 5%

Practicals are worth ~3x any single project and test whether you can redo
project techniques on new problems, unaided. Optimize for retention.

## Hard rules

- No late work without emailing the professor **before** the deadline.
- Staff stop answering questions 4 hours before a deadline (8 PM).
- Gradescope autograder is strict about paths, filenames, and capitalization.
  Wait for the score to appear before closing the tab.

## Host machine notes (primary desktop)

- AMD Ryzen 5 3600X (6c/12t), 16 GB RAM, virtualization enabled in firmware.
- Docker Desktop uses a WSL2 backend, so Hyper-V is active. This degrades
  VirtualBox to a slower backend — a deliberate, reversible tradeoff.
  Rollback command in [SETUP.md](SETUP.md).
- Keep VM disks on E: or D: (1.68 TB free), never C: (~128 GB free).

## Current state

- VirtualBox 7.2.16 installed; default machine folder points into `VMs/`.
- VM `cy2550-ubuntu`: Ubuntu (64-bit), 4096 MB RAM, 2 vCPU, 40 GB dynamic VDI, NAT.
- Ubuntu 26.04.1 desktop ISO in `ISOs/` (untracked).
- Remaining: install Ubuntu in the VM (interactive — you pick the
  username/password), and rename the GitHub repo to `cy2550`.

---

<div align="center">
  <p><em>© Vignesh Saravanakumar 2026 | Northeastern University</em></p>
</div>
