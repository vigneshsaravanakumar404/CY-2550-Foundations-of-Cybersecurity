# Project 2 Answers

## Part 1

### 1.1
-pbkdf2 turns the passphrase and a random salt into the AES key and IV by hashing them many times. A passphrase is too short and easy to guess to use as a key directly, so it has to be stretched, and the repeated hashing makes brute forcing slow.

### 1.2
The salt is random each time, so the key and IV are different and the output is different. If both files were the same, the encryption would be deterministic and an attacker could tell when the same message was sent twice without knowing the key.

### 1.3
1. ECB gave 3 distinct blocks and the most common one repeated 24 times. CBC gave 37 distinct blocks, each appearing once.
2. ECB leaked which blocks of the plaintext are the same and where they repeat, so the structure of the file shows through. An attacker can spot repeated values and patterns without ever getting the key.
3. What mode is being used, and does each record get its own random IV?

## Part 2

### 2.1
See screenshot 4. Screenshots 4 and 5 were taken on the edited file. secret.txt was changed back afterwards so secret.enc, a.enc and b.enc still decrypt to it.

### 2.2
1. Anyone can compute a SHA-256 hash, so the attacker can change the file, hash the new version, and send both. The hash will still match.
2. An HMAC needs a secret key that only we share. Without the key the attacker can't make a valid tag for a changed file.
3. With SHA-256 the attacker can change the file and fake the hash. With HMAC the attacker can still read, block or resend the message, but can't change it without it being detected.

## Part 3

### 3.1
See screenshot 6.

### 3.2
See screenshot 7.

### 3.3
1. It proves the person who uploaded the key controls that email account. It doesn't prove who they actually are.
2. Run gpg --fingerprint on the downloaded key and compare all 40 characters with the fingerprint my classmate reads to me in person. The fingerprint is a hash of the key, so a fake key would have a different fingerprint, and the attacker can't change what my classmate tells me face to face.

## Part 4

### 4.1
gpg --encrypt --recipient saravanakumar.vi@northeastern.edu --output message.gpg message.txt && gpg --decrypt --output decrypted.txt message.gpg && cat decrypted.txt

### 4.2
1. The pubkey enc packet holds a random session key encrypted with my RSA public key. The encrypted data packet holds the message encrypted with that session key.
2. RSA is slow and can only encrypt a small amount of data, while symmetric encryption is fast for any size.
3. Hybrid encryption.

### 4.3
1. The sender's private key.
2. The sender's public key.
3. The recipient's public key.
4. The recipient's private key.
5. Authenticity. A signature proves who sent the message and that it wasn't changed. Anyone can encrypt something with my public key, so encryption doesn't prove who sent it.

## Part 5
Key strength depends on the best attack against it, not just the number of bits. RSA can be attacked with fast factoring methods so it needs huge keys, while elliptic curve keys don't have attacks like that, so a 256-bit Ed25519 key is about as strong as a 3072-bit RSA key.

## Part 6
See puzzles.md.

## Part 7

### 7.1
AI used: Claude Opus 5.5 (Anthropic)
Prompt: Write me a Python function that encrypts a file with AES.
The first answer is saved as ai_crypto.py.

### 7.2
The main encryption is fine (AES-256-GCM with scrypt, a random salt and a random nonce). The problems are:

1. It accepts an empty password. An attacker can just guess an empty or short password and decrypt the file. This goes against key strength.
2. The scrypt cost is low (n=2**15) and hard coded. An attacker can brute force passwords faster, and the cost can't be raised later. This goes against key stretching.
3. The decrypted file is readable by every user on the computer. Other users can read the secret. This goes against least privilege.
4. Encrypting a file onto itself deletes it. One wrong command loses the data. This goes against availability.
5. Decrypted data is written to a .part file before the tag is checked, and Ctrl-C skips the cleanup. Tampered data can be left on disk. This goes against checking integrity before using data.
6. The .part file name is predictable and follows symlinks. An attacker can make it overwrite another file. This is a race condition (TOCTOU).

### 7.3
Changes in fixed_crypto.py:
1. Passwords under 12 characters are rejected (fixes 1).
2. scrypt cost raised to n=2**17 and saved in the file header so it can be changed later (fixes 2).
3. Output is written to a random temp file only the owner can read, and symlinks are not followed (fixes 3 and 6).
4. It refuses to use the same file as input and output (fixes 4).
5. The temp file is always cleaned up, and output is only kept after the tag checks out (fixes 5).

Round trip test:
python3 -c 'import fixed_crypto as F; F.encrypt_file("message.txt","message.txt.aes","correct horse battery staple"); F.decrypt_file("message.txt.aes","roundtrip.txt","correct horse battery staple")'
cmp message.txt roundtrip.txt && echo IDENTICAL
Output: IDENTICAL

## Extra Credit
Steps (all in CyberChef):
1. Normalise Unicode, NFD
2. Find / Replace the accent marks with Morse: caron to . , inverted breve below to - , breve below to a space
3. Find / Replace regex [Aa\r\n] with nothing, then two spaces with \n
4. From Morse Code (decode), letter delimiter space, word delimiter line feed
5. Vigenere Decode, key rick

Plaintext:
WERE NO STRANGERS TO LOVE YOU KNOW THE RULES AND SO DO I A FULL COMMITMENTS WHAT IM THINKING OF YOU WOULDNT GET THIS FROM ANY OTHER GUY I JUST WANNA TELL YOU HOW IM FEELING GOTTA MAKE YOU UNDERSTAND NEVER GONNA GIVE YOU UP NEVER GONNA LET YOU DOWN NEVER GONNA RUN AROUND AND DESERT YOU NEVER GONNA MAKE YOU CRY NEVER GONNA SAY GOODBYE NEVER GONNA TELL A LIE AND HURT YOU WEVE KNOWN EACH OTHER FOR SO LONG YOUR HEARTS BEEN ACHING BUT YOURE TOO SHY TO SAY IT INSIDE WE BOTH KNOW WHATS BEEN GOING ON WE KNOW THE GAME AND WERE GONNA PLAY IT ANNNNND IF YOU ASK ME HOW IM FEELING DONT TELL ME YOURE TOO BLIND TO SEE NEVER GONNA GIVE YOU UP NEVER GONNA LET YOU DOWN NEVER GONNA RUN AROUND AND DESERT YOU NEVER GONNA MAKE YOU CRY NEVER GONNA SAY GOODBYE NEVER GONNA TELL A LIE AND HURT YOU NEVER GONNA GIVE YOU UP NEVER GONNA LET YOU DOWN NEVER GONNA RUN AROUND AND DESERT YOU NEVER GONNA MAKE YOU CRY NEVER GONNA SAY GOODBYE NEVER GONNA TELL A LIE AND HURT YOU GIVE YOU UP GIVE YOU UP GIVE YOU UP GIVE YOU UP NEVER GONNA GIVE NEVER GONNA GIVE GIVE YOU UP NEVER GONNA GIVE NEVER GONNA GIVE GIVE YOU UP WEVE KNOWN EACH OTHER FOR SO LONG YOUR HEARTS BEEN ACHING BUT YOURE TOO SHY TO SAY IT INSIDE WE BOTH KNOW WHATS BEEN GOING ON WE KNOW THE GAME AND WERE GONNA PLAY IT I JUST WANNA TELL YOU HOW IM FEELING GOTTA MAKE YOU UNDERSTAND NEVER GONNA GIVE YOU UP NEVER GONNA LET YOU DOWN NEVER GONNA RUN AROUND AND DESERT YOU NEVER GONNA MAKE YOU CRY NEVER GONNA SAY GOODBYE NEVER GONNA TELL A LIE AND HURT YOU NEVER GONNA GIVE YOU UP NEVER GONNA LET YOU DOWN NEVER GONNA RUN AROUND AND DESERT YOU NEVER GONNA MAKE YOU CRY NEVER GONNA SAY GOODBYE NEVER GONNA TELL A LIE AND HURT YOU NEVER GONNA GIVE YOU UP NEVER GONNA LET YOU DOWN NEVER GONNA RUN AROUND AND DESERT YOU NEVER GONNA MAKE YOU CRY NEVER GONNA SAY GOODBYE NEVER GONNA TELL A LIE AND HURT YOU
