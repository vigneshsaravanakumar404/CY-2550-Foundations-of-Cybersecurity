# SkillBit Challenge #2

One PDF upload. Each page: title, accepted answer, then process.

Screenshot names: `sb2-c1-NN-<what>.png`, `sb2-c2-NN-<what>.png`.

## 1. 64 Types of Candy

- Title hint "64" plus the tags point to Base64, which is an encoding with no key.
- Charset `A-Za-z0-9+/`, length a multiple of 4. `TWV0YUNURn` always decodes to `MetaCTF{`.
- WSL: `echo '<string>' | base64 -d; echo`

### Flag

`MetaCTF{l37s_g0_w1th_d4rk_ch0c0l4t3}`: accepted 10/6/2026 1:46 PM (1 attempt).

## 2. IEEE754

- In progress.

## Submission

`sb2-screenshots.pdf`, built by `make_pdf.py` from `screenshots/`. It adds the challenge 2 page once its screenshots exist.
