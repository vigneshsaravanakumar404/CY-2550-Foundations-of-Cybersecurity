# SkillBit Challenge #0

**Due:** Fri Sep 25, 11:59pm (available until Sep 26, 11:59pm) · **20 pts** · one PDF upload, **one attempt**

## Task

Complete in the SkillBit CTF environment (https://app.skillbit.com/dashboard):

1. **Stacked Logs** — https://app.skillbit.com/challenges/13184 (10 pts)
2. **HiddenFiles** — https://app.skillbit.com/challenges/13119 (10 pts)

## Submission (one PDF, clearly labeled screenshots per challenge)

- **Accepted answer:** screenshot of the flag submitted and accepted.
- **Proof of process:** searches, tools, commands, intermediate outputs.

Rubric per challenge: 10 = flag + process · 5 = missing one · 0 = missing both.

Screenshot names: `sb0-c1-NN-<what>.png` (Stacked Logs), `sb0-c2-NN-<what>.png` (HiddenFiles).

## 1. Stacked Logs

### Approach / notes

- Log: `server.log` (4,999 lines) from cyberlabhost.
- Triage by level: 4,734 INFO, 243 WARN (slow queries / rate limits), **1 ERROR** at line 2335.
- The ERROR is a Flask traceback on `POST /api/validate`: `user_input = None` →
  `AttributeError: 'NoneType' object has no attribute 'strip'`.
- The error handler dumped **local variables**, including `flag` — information
  disclosure via verbose error logging.
- Commands: `awk '{print $3}' server.log | sort | uniq -c`, `grep -n -A 20 ERROR server.log`.

### Flag

`MetaCTF{unhandl3d_3xc3pt10ns_l34k_s3cr3ts}` — accepted 9/25/2026 7:34 PM (1 attempt).

## 2. HiddenFiles

### Approach / notes

### Flag

## Learnings
