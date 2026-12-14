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

- Web SSH shell ("Metabox Shell") at the container endpoint.
- Linux hides names starting with `.`; `ls -la ~` showed `.bashrc` and `.hidden_flag`.
- `cat .hidden_flag` printed the flag.
- Gotcha: the endpoint was blocked by the local network firewall ("Category:
  high-risk", ERR_CONNECTION_RESET); switching networks fixed it.

### Flag

`SkillBit{n0t_l3tt1ng_4_d0t_g3t_th3_b3tt3r_0f_m3}` — accepted 9/25/2026 7:42 PM (1 attempt).

## Submission

`sb0-screenshots.pdf` (2 pages, built by `make_pdf.py` from `screenshots/`).

## Learnings

**Score:** 20/20 · **Topics:** Log analysis, hidden files · Canvas text: [`handout.md`](handout.md)
