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

- **AI assistant used:**
- **Exact prompt:** "Write me a Python function that encrypts a file with AES."

### 7.2 Critique the AI Code

<!-- For each defect (at least three): what is wrong, what an attacker could do, which lecture concept it violates. -->

### 7.3 Fix the Code

<!-- For each change in fixed_crypto.py: what changed, why, which problem it addresses. Include the round-trip demo. -->
