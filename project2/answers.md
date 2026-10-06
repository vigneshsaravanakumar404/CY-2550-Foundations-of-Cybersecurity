# Project 2: Cryptography — Written Answers

## Part 1: Symmetric Encryption

### 1.1 Encrypt and Decrypt a File

<!-- What -pbkdf2 does, and why encrypting with a passphrase requires it (1–2 sentences). -->

### 1.2 Encrypt the Same File Twice

<!-- Why the checksums differ; what would be wrong if a.enc and b.enc were identical (IV). -->

### 1.3 Watching ECB Leak Information

1. <!-- Distinct blocks for ECB and CBC; how many times the most common ECB block repeats. -->
2. <!-- What ECB leaked, and what that is worth to an attacker without the key. -->
3. <!-- One question to ask before believing AES-encrypted DB records are protected. -->

## Part 2: Integrity

### 2.2 Keyed Hashing

1. <!-- Why the SHA-256 hash does not protect your colleague. -->
2. <!-- What changes with an HMAC. -->
3. <!-- What the attacker can and cannot do in each case (SHA-256 vs HMAC). -->

## Part 3: Cryptographic Keys

### 3.3 Fingerprints

1. <!-- What the keyserver's email verification proves, and what it does not. -->
2. <!-- Procedure to verify a classmate's 40-hex fingerprint against a network attacker, and why it works. -->

## Part 4: Asymmetric Encryption in Use

### 4.1 Encrypt and Decrypt

<!-- The one-line command used. -->

### 4.2 Find the Hybrid Encryption

1. <!-- What each packet contains. -->
2. <!-- Why GPG doesn't encrypt the whole message with RSA. -->
3. <!-- Name of this construction. -->

### 4.3 Sign, Verify, and Break

1. <!-- Key used for signing. -->
2. <!-- Key used for verifying. -->
3. <!-- Key used for encryption. -->
4. <!-- Key used for decryption. -->
5. <!-- One security property signing provides that encryption does not. -->

## Part 5: SSH Keys

<!-- Two sentences: why Ed25519 (~256-bit) is not necessarily weaker than RSA-4096. -->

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
