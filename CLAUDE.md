# CLAUDE.md — CY2550 working rules

Project-local rules for Claude Code in this repo. Do not apply these to
other projects.

## Git commit discipline (standing rule)

This repo is a GitHub repo. Keep it continuously up to date with clean,
descriptive history:

1. **At every major milestone** within an assignment — a working exploit, a
   passing checkpoint, a cracked hash set, a completed sub-task — stage the
   relevant files and make a commit whose message names the assignment and what
   was achieved.
2. **When an assignment is finished in its entirety**, make a dedicated
   completion commit that says so explicitly.
3. Before starting work in a session, note which assignment/task is in progress
   so commits are attributable.

Commit message format:

    P<N> <assignment name>: <what changed>

    Examples:
      P0 VM + GitHub setup: initialize course repo and drive structure
      P3 Password cracking: crack first 5 MD5 hashes with john + rockyou
      P3 Password cracking: COMPLETE — all hashes cracked, writeup submitted

Non-project work uses the same shape with its own tag: `HW<N>` for homeworks,
`CTF` for CTF challenges, `Practical<N>` for practical prep, `Repo` for
repository-wide maintenance (layout, docs, grades).

## Repo layout

Items live in capitalized top-level folders: `Projects/P0N-<name>/`,
`Practicals/PR0N-<name>/`, `Quizzes/Q0N-<name>/`, `Exams/`, `CTF/` (SkillBit and
Juice Shop extra credit), `Lectures/`, `Notes/`, `Syllabus/`. Each item folder
holds a `README.md` plus `handout/`, `submission/`, `screenshots/` and `work/`
subfolders as needed. Scores go in `grades.csv`; regenerate `GRADES.md` with
`python tools/make_grades.py`.

**Authorship (standing rule):** this repo
(`vigneshsaravanakumar404/CY-2550-Foundations-of-Cybersecurity`) is Vignesh's
personal repo, so Claude co-author trailers and the `.claude/` / `CLAUDE.md`
files are fine here. Anything pushed to a *different* remote that is submitted
or graded (a course-provided repo, GitHub Classroom, an uploaded archive) must
contain no `Co-Authored-By: Claude` trailers, no "Generated with Claude Code"
lines, and no Claude Code files or transcripts. In that case, stop and confirm
before pushing. Before committing anywhere, show the staged diff and the
author/committer that will be recorded.

## Coursework skill

`/coursework` (`.claude/skills/coursework/`) is the guided walkthrough for any
assignment: learn-mode steps, screenshot cues, learnings, and practical drills.

Use `main` as the branch. Never commit secrets, VM/OS images, wordlists, or
capture files — `.gitignore` covers these, but double-check `git status`
before committing in this security course.

## AI usage on assignments

Per the professor's in-class clarification (Fall 2026), the printed syllabus is
outdated: AI **is** allowed to help with coursework, including writing code,
provided it is not used *extensively* and you can explain your submitted work.
What remains strictly banned is copying from other students. So: Claude may
help write and debug assignment code here. Prioritize the user understanding
the solution — practicals (30% of the grade) are proctored and test whether the
techniques can be reproduced unaided.

See `Syllabus/syllabus.md` for the archived syllabus (the outdated AI clause is
annotated inline).
