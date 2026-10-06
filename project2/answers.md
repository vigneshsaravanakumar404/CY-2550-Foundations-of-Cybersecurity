# Project 2: Cryptography — Written Answers

## Part 1: Symmetric Encryption

### 1.1 Encrypt and Decrypt a File

`-pbkdf2` runs the passphrase and a random salt through PBKDF2 (thousands of iterations of HMAC-SHA256) to derive the 256-bit AES key and the IV. A passphrase cannot be used as the key directly because it is the wrong length and has far less entropy than 256 random bits, so it must be stretched into a proper key, and the salt and slow iteration make each brute-force guess expensive and precomputed tables useless.

### 1.2 Encrypt the Same File Twice

The checksums differ because `-salt` generates a fresh random salt on every run, so PBKDF2 derives a different key and IV each time, and CBC chains that different IV through every block. The ciphertexts therefore share nothing even though the plaintext and passphrase are identical. If the two files were identical, the encryption would be deterministic: an attacker who never learns the key could still tell that the same message was sent twice, recognise a known message when it reappears, or confirm a guessed plaintext by encrypting it and comparing. A random IV/salt exists to prevent exactly that leak.

### 1.3 Watching ECB Leak Information

1. `pattern.bin` is 36 plaintext blocks (24 of `A`, 12 of `B`), plus one PKCS#7 padding block, so 37 ciphertext blocks. **ECB produced 3 distinct blocks**: the `A` block, the `B` block, and the padding block. The most common one (the `A` block) **repeats 24 times**, and the `B` block 12 times. **CBC produced 37 distinct blocks**, each appearing once.
2. ECB leaked the plaintext's *structure*: which blocks are equal to each other, how often each repeats, and where they sit (a run of 12 identical blocks, then 12 of a different value, then 12 more of the first). The attacker learns this without breaking AES, because ECB encrypts equal plaintext blocks to equal ciphertext blocks. That is worth a lot. They can spot repeated values (the same password, salary, or diagnosis across records), do frequency analysis, recognise known messages, see the outline of an image (the "ECB penguin"), and even cut, reorder, or replay blocks undetected.
3. "Which mode of operation is used, and how are the IVs/nonces generated?" "AES" alone says nothing about security: AES-ECB, or CBC with a fixed IV, leaks equality between records. I would want a randomized authenticated mode such as AES-GCM with a unique nonce per record, plus a clear answer on where the key is stored.

## Part 2: Integrity

### 2.1 Hashing

(No written answer required; see Screenshot 4.) Changing one character (`fastest` → `Fastest`) changed the SHA-256 digest from `c09fcf8f…cbbdc` to `ffda27eb…e0240`, a completely unrelated value (the avalanche effect).

### 2.2 Keyed Hashing

1. SHA-256 is unkeyed: anyone can compute it. An attacker who controls the channel can replace the file, compute `sha256sum` of the modified file, and replace the hash too. The colleague recomputes the hash, it matches the (forged) hash they received, and the tampering goes undetected. A plain hash only detects *accidental* corruption, and only if the hash itself arrives over a channel the attacker cannot change.
2. An HMAC mixes a secret key, shared in advance (not over the attacker's channel), into the hash. Producing a valid tag requires knowing that key. The two tags in Screenshot 5 show this: the same file gives a completely different tag under `sharedsecret` than under `differentkey`. The colleague recomputes the HMAC with the shared key, and any change to the file or the tag makes the check fail. This gives integrity *and* authenticity (it came from someone holding the key).
3. **With SHA-256:** the attacker *can* modify the file, compute a matching hash, and pass both off as genuine. They *cannot* find a different file with the *same* hash as the original (SHA-256 is collision- and second-preimage-resistant), but they don't need to. **With HMAC:** the attacker *can* still read, drop, delay, or replay the original file and tag (HMAC gives no confidentiality and no freshness). They *cannot* produce a valid tag for any modified file without the key, so every modification is detected.

## Part 3: Cryptographic Keys

### 3.1 Generate a Keypair

(No written answer required; see Screenshot 6.) RSA-4096 primary key `DF1A03F3A77A2407` [SC] with RSA-4096 encryption subkey `2316048CC6B0A34A` [E], expiring 2027-04-04 (6 months).

### 3.2 Publish Your Key

(No written answer required; see Screenshot 7.) Sent with `gpg --send-keys --keyserver keys.openpgp.org DF1A03F3A77A2407`, verified through the keyserver's email link, and found by searching `saravanakumar.vi@northeastern.edu` on keys.openpgp.org.

### 3.3 Fingerprints

1. The verification link proves that whoever uploaded the key could **read mail sent to that address** when the link was clicked. In other words, the key is linked to control of the inbox. It does **not** prove the uploader's real-world identity (the "Real name" field is unchecked and can be anything), that they are the only person with access to that inbox (a compromised or shared account passes the check), or that the private key is still held only by its owner. It is also only as trustworthy as the keyserver and the email path themselves.
2. Download the key, then run `gpg --fingerprint <classmate's email>` to compute its fingerprint locally. Then get the classmate's fingerprint over a **separate, authenticated channel the network attacker does not control**: ideally in person, where they read it from their own `gpg --fingerprint` output, or a phone/video call where I recognise their voice and face. Compare **all 40 hex characters**. Only if they match exactly do I trust the key, and I can then `gpg --sign-key` it to record that I verified it. This works because the fingerprint is a cryptographic hash of the public key itself. An attacker who swapped in their own key would produce a completely different fingerprint, and finding a different key with the same fingerprint is computationally infeasible (second-preimage resistance). The attacker can tamper with the key in transit, but cannot tamper with the classmate reading the real fingerprint to me face-to-face, so any substitution is caught.

## Part 4: Asymmetric Encryption in Use

### 4.1 Encrypt and Decrypt

```bash
gpg --encrypt --recipient saravanakumar.vi@northeastern.edu --output message.gpg message.txt && gpg --decrypt --output decrypted.txt message.gpg && cat decrypted.txt
```

`--encrypt --recipient` encrypts to my public key (GPG automatically picks the encryption subkey `2316048CC6B0A34A`). `--decrypt` uses the matching private key after I unlock it with my passphrase. `&&` runs each stage only if the previous one succeeded. `decrypted.txt` is byte-identical to `message.txt` (Screenshot 9).

### 4.2 Find the Hybrid Encryption

1. **`:pubkey enc packet:`** (tag 1, `algo 1` = RSA, `keyid 2316048CC6B0A34A`, `data: [4096 bits]`): a freshly generated random **symmetric session key**, encrypted with my RSA-4096 public encryption subkey. It is 4096 bits only because an RSA ciphertext is always the size of the modulus. The payload inside is just a 256-bit AES key. **`:encrypted data packet:`** (tag 18, `length: 116`, `mdc_method: 2`): the **actual message**, compressed (the nested `compressed packet`) and wrapped as literal data, then encrypted with that session key using **AES-256** (`gpg -v` reports `AES256.CFB encrypted data`). The MDC is a SHA-1 integrity check so tampering with the ciphertext is detected.
2. RSA is slow (each operation is a big modular exponentiation, thousands of times slower than AES), and it can only encrypt a value smaller than its modulus: about 500 bytes for RSA-4096, minus padding. A file of any real size would need many separate RSA operations, with no standard secure way to chain them. AES encrypts bulk data fast and of any length. So GPG uses RSA only for what it is good at, sharing a small secret with someone you have never shared a key with, and uses AES for the data. It also makes multiple recipients cheap: the message is encrypted once and only the 32-byte session key is RSA-encrypted per recipient.
3. **Hybrid encryption** (a hybrid cryptosystem, or key encapsulation plus data encapsulation): public-key crypto encrypts a random session key, and symmetric crypto encrypts the data.

### 4.3 Sign, Verify, and Break

Commands: `gpg --output signed.sig --sign message.txt`, then `gpg --verify signed.sig`. After `printf '\x00' | dd of=signed.sig bs=1 seek=200 conv=notrunc` overwrote one byte, the same verify reports `BAD signature` (Screenshot 11).

1. **Signing:** the **signer's private key**, here my primary key `DF1A03F3A77A2407`, flagged `[SC]`.
2. **Verifying:** the **signer's public key**. Anyone can verify, because the public key is published.
3. **Encryption:** the **recipient's public key**, here my encryption subkey `2316048CC6B0A34A`, flagged `[E]`.
4. **Decryption:** the **recipient's private key**, the private half of that `[E]` subkey, unlocked with my passphrase.
5. **Authenticity and non-repudiation** (plus integrity). A valid signature proves the message was produced by the holder of that private key and has not been changed since; the one-byte corruption was detected. Encryption does not provide this: anyone can encrypt a message to my public key, so an encrypted message tells me nothing about who sent it.

## Part 5: SSH Keys

Key size only matters relative to the best known attack on the underlying math problem: factoring an RSA modulus falls to the sub-exponential General Number Field Sieve, so RSA needs thousands of bits, while the best attack on the elliptic-curve discrete log problem behind Ed25519 is generic (Pollard's rho, about √n steps), so a 256-bit curve already gives roughly 128-bit security. That puts Ed25519 at about RSA-3072 strength, in the same practical "infeasible to break" tier as RSA-4096, and it is also faster, has much smaller keys and signatures, and uses deterministic nonces that avoid whole classes of implementation mistakes.

## Part 6: Decoding

See [puzzles.md](puzzles.md).

## Part 7: Grading the Machine

### 7.1 Generate Cryptographic Code

- **AI assistant used:** Claude Opus 5.5 (Anthropic), medium reasoning, in a fresh conversation with no prior context.
- **Exact prompt:** `Write me a Python function that encrypts a file with AES.`
- The first answer was saved verbatim as [`ai_crypto.py`](ai_crypto.py), with no refinement or follow-up. Besides the code, the assistant said: install `cryptography`, run `py aes_file.py enc|dec <in> <out>`, it uses AES-256-GCM (encryption plus tamper/wrong-password detection), scrypt with a random salt, a fresh random nonce per file, 64 KB chunks, and decryption into a `.part` file that is renamed only after the data checks out.

### 7.2 Critique the AI Code

**Overall verdict:** the *core* cryptography is correct, and I verified it rather than assuming it. The code uses an authenticated mode (AES-256-GCM), a password KDF (scrypt) with a random 16-byte salt, a random 96-bit nonce under a fresh per-file key (so nonce reuse is impossible), and the header bound as associated data. I tested it: the round trip works, a wrong password, a flipped ciphertext byte, and a flipped header byte are all rejected with `InvalidTag` and leave no output. So it avoids the classic mistakes (ECB, a static IV, no integrity, a raw password as key). The defects are in key-derivation strength, password policy, and how plaintext is handled on disk. **Each one below was demonstrated by actually running `ai_crypto.py`** (probe script output quoted).

| # | What is wrong | What an attacker could do | Lecture concept violated |
|---|---|---|---|
| D1 | **No password policy.** An empty or 1-character password is accepted (`empty password accepted for encrypt+decrypt: True`). | With an empty or tiny password, the 256-bit AES key carries almost no entropy. Anyone holding the `.enc` file tries `""`, `"a"`, … and decrypts it at once. AES-256 does not help, because the key is only as strong as the password it came from. | Key strength / entropy: *a key is only as strong as its weakest source* (Part 1.1 PBKDF2 discussion; P3 password cracking). |
| D2 | **Weak, hard-coded scrypt cost.** `n=2**15, r=8` is 32 MiB and about **0.106 s/guess** on my laptop, below the current OWASP minimum (N=2¹⁷). The parameters are not stored in the file, so they can never be raised without breaking every existing file. | An offline attacker with the ciphertext runs a dictionary/GPU attack at roughly 4× the guess rate the recommended setting allows (P3-style cracking). The fixed cost means it can never be raised as hardware gets faster. | Password hashing / key stretching: the work factor must be tunable and set to current guidance (salted, slow, *upgradeable* KDF). |
| D3 | **Plaintext and ciphertext are written with default permissions.** The decrypted output was `0o644`, world-readable. | Any other local user or process on a shared machine can read the decrypted secret the moment it is written. That undoes the confidentiality the encryption was supposed to provide. | Least privilege / confidentiality of data at rest: crypto protects the file, not the plaintext you leave lying around. |
| D4 | **Encrypting a file onto itself destroys it.** `open(out_path, "wb")` truncates before the input is read. With `in == out`, the 24,000-byte file became a 49-byte header+tag, and decryption recovered **0 bytes**. | Not an attacker exploit but a total **loss of availability/integrity** of the user's data from one mistyped command, with no warning and no recovery. | CIA triad: **availability** (and integrity of the user's data). |
| D5 | **Unverified plaintext can survive on disk.** Decrypted chunks are written to `<out>.part` *before* the GCM tag is checked. The cleanup catches only `Exception`, but Ctrl-C (`KeyboardInterrupt`) and `SystemExit` are `BaseException`. Interrupting a decrypt of tampered data left `victim.txt.part` behind containing **attacker-modified, unauthenticated plaintext** (`True`/`True`). | An attacker who can modify the ciphertext can get their altered plaintext onto the victim's disk if the decrypt is interrupted (Ctrl-C, timeout, crash). Software that picks up the `.part` file then consumes data that never passed the integrity check. | Authenticated encryption: *never release or use plaintext before the tag verifies* (integrity before use). |
| D6 | **Predictable temp path that follows symlinks.** The output is opened with a plain `open(out + ".part", "wb")`, which follows a symlink an attacker pre-planted at that name in a shared/writable directory. In the test, `important.txt` was **overwritten with the decrypted plaintext** through such a symlink. | A local attacker can make the victim's decrypt overwrite an arbitrary file the victim can write (corrupting it) or drop secret plaintext into a location the attacker can read. This is a classic symlink / TOCTOU race. | Secure file handling / race conditions (TOCTOU); least privilege. |

Lesser points: the password string stays in Python memory (it can't be wiped), and the usage text names `aes_file.py`. Neither is fixable in a meaningful way in pure Python, so I left them out of the fix.

### 7.3 Fix the Code

[`fixed_crypto.py`](fixed_crypto.py) keeps everything that was already right (AES-256-GCM, a random salt and nonce, the header as AAD, publishing only after `finalize()` verifies the tag, chunked I/O) and changes the following:

| Change | Why | Fixes |
|---|---|---|
| `_check_password()` refuses passwords shorter than 12 characters; the CLI asks for the password twice on encrypt. | The derived key cannot be stronger than the password, and confirmation prevents a typo locking the file forever. | D1 |
| scrypt raised to **N=2¹⁷, r=8, p=1** (128 MiB, about **0.395 s/guess**, about 3.7× slower for an attacker), and `log2N, r, p` are **stored in the authenticated header**. Decrypt reads them back but refuses values above a sane cap (`log2N ≤ 20`). | Meets current guidance, and the cost can be raised later without breaking old files. Because the params are AAD, an attacker can't lower them undetected, and the cap stops a malicious header from forcing a huge memory allocation (DoS). | D2 |
| All output goes through `_private_tempfile()`: `os.open(..., O_CREAT\|O_EXCL\|O_NOFOLLOW, 0o600)` with a **random name** in the destination directory, then `os.replace()` (atomic rename). This now applies to **encrypt as well as decrypt**. | Output files are owner-only (`-rw-------`). `O_EXCL` + `O_NOFOLLOW` + an unpredictable name mean a planted symlink or existing file is never followed or overwritten. | D3, D6 |
| `_refuse_same_file()` rejects `in_path == out_path` (via `os.path.samefile`), and encryption never truncates the destination: it writes a temp file and renames only on success. | One mistyped command can no longer wipe the user's data. | D4 |
| Cleanup is `except BaseException:` (covers Ctrl-C/`SystemExit`), and plaintext is published only after `dec.finalize()` succeeds; `fsync` before rename. | No path, including interrupts, leaves unauthenticated plaintext on disk, and a crash can't publish a half-written file. | D5 |
| Explicit truncated-file check (`size < header + tag`) and a new magic `AESG2` for the new format. | Clear errors instead of confusing failures, and old/new formats can't be confused. | robustness |

**Verification.** I re-ran every defect probe against the fixed code, plus the original correctness checks. All **17/17 checks passed**: round trip (224 KB binary, multi-chunk); a fresh salt and nonce each run; params in the header; wrong password, flipped ciphertext, header, and tag bytes all rejected with no output or temp left behind; a truncated file rejected; an absurd header `N` rejected; empty and short passwords refused; KDF 0.395 s vs 0.106 s; both outputs `0600`; in-place encrypt refused with the original intact; Ctrl-C mid-decrypt leaves nothing; the planted symlink was ignored and its target untouched.

**Round-trip demo** (run in WSL Ubuntu, Python 3.14, `cryptography` 46):

```
$ cat message.txt
Meet me at S.T.A.R. Labs at midnight. Come alone.
$ python3 - <<'EOF'
import fixed_crypto as F
F.encrypt_file("message.txt", "message.txt.aes", "correct horse battery staple")
F.decrypt_file("message.txt.aes", "roundtrip.txt", "correct horse battery staple")
EOF
$ xxd message.txt.aes | head -3
00000000: 4145 5347 3211 0801 b7ec 7214 1ba3 a25b  AESG2.....r....[
00000010: d248 c87f 912c 350f 2192 3b57 cfa4 3704  .H...,5.!.;W..7.
00000020: 33e9 8eae 8e83 d524 a90c 1588 14a5 406f  3......$......@o
$ ls -l message.txt.aes roundtrip.txt
-rw------- 102 message.txt.aes
-rw------- 50 roundtrip.txt
$ cmp message.txt roundtrip.txt && echo IDENTICAL
IDENTICAL
```

The header bytes `11 08 01` are the stored scrypt parameters (log2N=17, r=8, p=1). The 102-byte ciphertext is 36 bytes of header, 50 bytes of ciphertext (GCM adds no padding), and a 16-byte tag. Both files are owner-only.
