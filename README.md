# CY2550 — Foundations of Cybersecurity (Fall 2026)

Northeastern University · Prof. Sakib Miazi / Hsiao An (Justin) Wang
Tue 11:45–1:25, Thu 2:50–4:30 · EXP 203

This drive (E:, Crucial MX300 SSD, 489 GB) is dedicated to CY2550 work.
It is a separate physical disk from the Windows OS drive (C:).

## Layout

| Folder        | Purpose                                                  |
|---------------|----------------------------------------------------------|
| `VMs/`        | Virtual machine disks and snapshots (the big consumer)   |
| `ISOs/`       | Installer images and course-provided `.ova` / `.vmdk`    |
| `projects/`   | Project 0–8 working dirs and git repos                   |
| `practicals/` | Practical prep, cheat sheets, command drills             |
| `notes/`      | Lecture notes                                            |
| `ctf/`        | Skillbit weekly CTF work                                 |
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

## Host machine notes

- AMD Ryzen 5 3600X (6c/12t), 16 GB RAM, virtualization enabled in firmware.
- Docker Desktop uses a WSL2 backend, so Hyper-V is active. This degrades
  VirtualBox to a slower backend. See notes/vm-setup.md once decided.
- Keep VM disks on E: or D: (1.68 TB free), never C: (~133 GB free).
