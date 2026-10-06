# Project 2: Part 6 — Decoding Puzzles

## Puzzle 1 (CyberChef)

**Final plaintext:** `I got a jar of dirt`

(This is Jack Sparrow's line from *Pirates of the Caribbean: Dead Man's Chest*.)

**Operation chain (CyberChef recipe, top to bottom):**

| # | CyberChef operation | Direction | Key / settings | Hint |
|---|---|---|---|---|
| 1 | Vigenère Decode | Decode (decrypt) | Key **`dirt`** | "*repeating characters*… you'll need a key… try *dirt*" |
| 2 | Substitute | Decode: QWERTY layout → alphabet | Plaintext: `qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM`; Ciphertext: `abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ` (keyboard substitution: the k-th key on a QWERTY keyboard becomes the k-th letter of the alphabet) | "*substitute*… *(QWERTY)* bored" |
| 3 | From Base64 | Decode | Alphabet `A-Za-z0-9+/=`, remove non-alphabet chars | "that *trailing equals sign*" |
| 4 | From Binary | Decode | Delimiter: Space, byte length 8 | "all those *0's and 1s*" |

Equivalent recipe link (it reproduces the plaintext when opened in CyberChef):
`https://gchq.github.io/CyberChef/#recipe=Vigen%C3%A8re_Decode('dirt')Substitute('qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM','abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ',false)From_Base64('A-Za-z0-9%2B/%3D',true,false)From_Binary('Space',8)`

**Working (output after each step, first 48 characters):**

0. Ciphertext: `GZKoGZKoGZKnGZHuGZHoGZHnGZKuGZHuGHKnGZKuGZKuGHKn…GZH=`
   The repeating `GZKo`/`GZHu` chunks hint at a short repeating key over very repetitive plaintext.
1. After Vigenère decode with `dirt`: `DRTvDRTvDRTuDRQbDRQvDRQuDRTbDRQbDZTuDRTbDRTbDZTu…DRQ=`
2. After QWERTY → ABC substitution: `MDEwMDEwMDEgMDAxMDAwMDAgMDExMDAxMTEgMDExMDExMTEg…MDA=`
   (`MDEw` and `MDAx` are what Base64 of `010`/`001` looks like, and the `=` is still there.)
3. After From Base64: `01001001 00100000 01100111 01101111 01110100 00100000 …`
4. After From Binary: `I got a jar of dirt`

Check: re-encoding the plaintext in reverse (To Binary → To Base64 → ABC→QWERTY → Vigenère encode `dirt`) reproduces the ciphertext exactly.

## Puzzle 2 (dCode)

**Final plaintext:** `NOT ALL TREASURES SILVER AND GOLD MATE`

(This is a play on "Not all treasure is silver and gold, mate" from *Pirates of the Caribbean*. The ciphertext itself encodes exactly the words above.)

**Operation chain:**

| # | Operation (dCode tool) | Direction | Key / settings | Hint |
|---|---|---|---|---|
| 1 | Monoalphabetic Substitution | Decrypt | Coded → plain: `C→0 Y→1 B→2 E→3 R→4 I→5 S→6 F→7 U→8 N→9` (from the hint image `Crypto.jpeg`, key word **CYBERISFUN**); spaces kept | "Take it as a *substitute*" |
| 2 | Columnar Transposition | Decrypt | **5 columns**, natural key `12345`; spaces are kept **as characters in the grid** (124 chars, padded to 125 = 25 rows × 5) | "stuck in a *5" wide box*… *keep some space*" |
| 3 | Multitap (phone keypad, ABC) | Decode | Standard keypad (`7=PQRS`, `9=WXYZ`); a single space separates letters, `0` = word space | "*phone* a friend" |
| 4 | Atbash | Decrypt | Standard reversed alphabet A↔Z | "*(at)bash*… *reverse* that attitude" |

**Working (output after each step):**

0. Ciphertext:
   `S NSSR NRE RRF URN U NSNU RNSS UNR URR EU NN S   UI NS RUN RU  SE CN ISCNR ICN CRUNERUCFS R  CIS N  I  S R  ER  FSURNS I SNU`
1. After substitution (all digits; this looked like nothing, which is why the next hint mentions a box):
   `6 9664 943 447 849 8 9698 4966 894 844 38 99 6   85 96 489 48  63 09 56094 509 0489348076 4  056 9  5  6 4  34  768496 5 698`
2. After the 5-column transposition (the grid is filled in column by column and read out row by row; now runs of repeated keypresses appear, which is "anticlimactic"):
   `6 555 4 0 9999 666 666 0 4 444 888 9999 44 333 444 888 44 0 44 777 666 33 888 444 0 9999 6 9 0 8 555 666 9 0 66 9999 4 888`
3. After multitap:
   `MLG ZOO GIVZHFIVH HROEVI ZMW TLOW NZGV`
4. After Atbash:
   `NOT ALL TREASURES SILVER AND GOLD MATE`
