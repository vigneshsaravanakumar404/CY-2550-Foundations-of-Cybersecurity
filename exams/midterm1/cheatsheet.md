# EXAM FORMAT
- 60 min, 31 Qs, 45 pts. Types: short/long answer, MCQ, T/F, fill-in. Covers History → Access Control (NOT social engineering). No RSA/DH math, just concepts. Answer in the professor's terms: "computationally bounded", "trusted/untrusted channel", "ambient authority", "work factor".
- Answer recipe for "explain" questions: **claim → mechanism → consequence/attack → fix.**

# 1. HISTORY
## Practice answers
- **Q1: Was "hacker" always offensive?** No. It was coined at MIT about exploring the phone system and meant "someone who enjoys exploring and learning how systems work". It grew out of phreaking. The shift came when intent moved from **exploration to exploitation**: free calls, then reputation (worms, defacements), then business (organized crime, botnets, banking trojans), then nation-states. "The technical skill never changed. What changed was the intent."
## Key ideas (no dates asked)
- **Phreaking:** exploring the phone network. The Cap'n Crunch whistle's 2600 Hz tone made AT&T think a call was paid. "The point was seeing how the network worked." Phreakers → hackers.
- **Exploration vs exploitation:** same technique, different intent. "The law followed the intent, not the skill."
- **Era order:** phreaking → ARPANET (insecure from the start) → CFAA + Morris worm → mass internet (always-on meets software never built for a hostile net) → **reputation era** (Melissa, ILOVEYOU, Code Red, Slammer, defacements, Anonymous/LulzSec; "exploration and status") → **business era** (Gonzalez/TJ Maxx 46M cards, RBN bulletproof hosting, Storm botnet for rent, Zeus as a product; attacks become a supply chain) → **states** (Aurora/PLA 61398, Stuxnet crossed an air gap and broke centrifuges, Sony/North Korea, OPM, Equifax) → AI.
- **CFAA:** first major US computer-crime law. It bans "unauthorized access" to "protected computers" and is deliberately broad. WarGames came up in the debate.
- **Morris worm:** sendmail bug plus the first documented buffer overflow. A replication bug crashed about 10% of ARPANET. First CFAA conviction. "Intent is not a defense; authorization is."
- **Worm** spreads by itself. **Virus** needs a host program. **Botnet** = many machines controlled by one attacker.
## Week 1 foundations
- **CIA + 2:** Confidentiality (no unauthorized reading), Integrity (no unauthorized changes), Availability (there when needed; the one people forget, e.g. ransomware), plus Authenticity (no spoofing) and Non-repudiation (the sender can't deny it). The properties trade off against each other.
- **Control types:** Administrative (policy, training), Technical (firewall, encryption), Physical (locks). **Control functions:** Preventive / Detective / Corrective. A camera is physical + detective.
- **NIST CSF:** Identify → Protect → Detect → Respond → Recover. **LLM failures:** hallucination, stale knowledge, insecure defaults (hardcoded key, ECB), context blindness.

# 2. CRYPTO I (FOUNDATIONS + SYMMETRIC)
## Practice answers
- **Q2: Computational security vs perfect secrecy.**
  - **Perfect (information-theoretic, Shannon):** the ciphertext reveals NO information about the plaintext, even to an attacker with unlimited computation. Their belief doesn't change after seeing it.
  - **Computational:** breakable in principle, but "not in any time that matters". It assumes a **computationally bounded** attacker.
  - **Example:** an OTP ciphertext of length n decrypts to every possible n-length plaintext under some key, so infinite compute learns nothing. AES-128 could in theory be brute-forced (2^128 keys), but that's infeasible. "OTP is perfectly secure and nobody uses it; AES is only computationally secure and everybody does."
- **Q5 (T/F): "XOR is the primary strength of CBC" → FALSE.** The strength is the **random IV plus chaining**: identical plaintext blocks give different ciphertext. XOR is just how they're combined; confidentiality comes from AES. A fixed IV still uses XOR but is "most of the way back to ECB".
- **Q6: ECB's problems and the fix.**
  - ECB encrypts each block independently with the same key, so it's **deterministic**: the same plaintext block always gives the same ciphertext block, and patterns leak (the penguin/padlock image is still visible).
  - **CBC:** XOR each plaintext block with the previous ciphertext block, starting from a fresh random IV for each message: Ci = E_K(Pi ⊕ Ci−1), C0 = IV.
  - CBC is stronger because each ciphertext block depends on the IV and every earlier block, so repeats are hidden.
  - **AES-GCM** is better still: it adds integrity, which CBC lacks.
- **Q9 (MCQ): OTP achieves → perfect secrecy only.** It's not feasible for data of any size, because the key must be as long as the message ("to send a GB privately you must first share a GB privately").
- **Q10: Conditions for OTP perfect secrecy.**
  1. Key at least as long as the message.
  2. Key truly random (not a PRNG).
  3. Key used **exactly once**, then destroyed. If reused, C1⊕C2 = M1⊕M2, and crib-dragging recovers both (VENONA).
  4. Key shared over a **trusted channel** and kept secret.
## Key concepts
- Cryptography creates secrets, cryptanalysis breaks them, cryptology is both. **Symmetric:** Ke = Kd, D_k(E_k(m)) = m. **Encryption alone gives confidentiality only.** Integrity and authenticity need a MAC or signature.
- **Eve (passive):** reads. Threatens C. **Mallory (active):** reads, modifies, deletes. Threatens C, I and A.
- **Kerckhoffs:** secure even if everything except the key is public. **Shannon's maxim:** "the enemy knows the system". So no security through obscurity.
- **Attack models:** ciphertext-only < known-plaintext < chosen-plaintext < chosen-ciphertext (any can be adaptive). Slides name CPA and CCA.
- **Trusted vs untrusted channel:** ciphertext can travel over an untrusted channel. The **key** must already have been shared over a trusted one. That's the key distribution problem, which leads to DH/RSA.
| Cipher | Key space | Break | Lesson |
|---|---|---|---|
| Caesar | 26 | brute force | key space must be big |
| Mono-substitution | 26! ≈ 4×10^26 | frequency analysis (Al-Kindi; E ≈ 12%, TH, THE) | big key space is necessary, NOT sufficient |
| Vigenère | grows with key length | Kasiski: gaps between repeats are multiples of key length (GCD); then split into Caesars | a repeating key leaks structure |
| OTP | = message length | only by key reuse | perfect but impractical |
- **Master rule:** "a cipher fails when structure in the plaintext survives into the ciphertext." Fixes: **large blocks** (block ciphers) and **varying substitutions** (polyalphabetic/stream).
- **XOR:** A⊕A = 0, A⊕0 = A, so (M⊕K)⊕K = M. **Encoding ≠ encryption:** Base64 has no key.
- **How to make symmetric crypto computationally secure:**
  - Large key space (DES's 56 bits is too small; AES ≥ 128).
  - Large blocks.
  - No repeating keys or patterns.
  - A randomized mode (fresh IV, never ECB).
  - A public, well-studied algorithm with a secret key shared securely.
| | DES | AES |
|---|---|---|
| Origin | IBM, NSA-modified, 1977 | Rijndael, NIST 2001 |
| Block / key | 64 / 56 bits | 128 / 128-192-256 |
| Rounds | 16 | 10/12/14 |
| Status | insecure (brute-forceable key) | secure, fast in hardware and software |
- **Obsolete:** DES, 3DES, RC4, Blowfish. **Modes:** ECB (never use), CBC (random unpredictable IV, not secret, sent with the ciphertext; confidentiality only, bit-flipping works without a MAC), **AES-GCM** (AEAD: confidentiality + integrity; the default), CTR (encrypt nonce‖counter then XOR; parallel; never reuse the nonce).
- **Confusion** hides the key↔ciphertext relationship (substitution). **Diffusion** spreads each plaintext bit over many ciphertext bits (permutation).

# 3. CRYPTO II (PUBLIC KEY, HASH, SIGNATURES, PKI, TLS)
## Practice answers
- **Q3: Share a key with passive Trudy.**
  - **(A) DH:** agree on g and p publicly. Each picks a secret a or b and never sends it. Send A = g^a mod p and B = g^b mod p. Both compute g^ab = K. Trudy sees g, p, A, B but would need the discrete log, which is infeasible. Then use K with AES.
  - **(B) Hybrid RSA:** Bob publishes P_Bob. Alice picks a random AES key K and sends RSA(P_Bob, K). Only Bob can decrypt it. Then use AES(K).
  - **Point:** no secret ever crosses the wire.
- **Q4: Active Trudy. Can hashing alone guarantee authenticity? NO.** A hash has no secret: "anyone who can change M can recompute H(M)". Trudy swaps in her own key or value and recomputes the hash; Bob's check passes (MITM). Fix: bind it to a secret or trusted identity, e.g. **HMAC** with a pre-shared key, a **digital signature** whose public key was verified out of band, or a **CA certificate**.
- **Q7 (MCQ) → "complexities of very hard mathematical problems":** factoring (RSA), discrete log (DH), elliptic-curve discrete log (ECC). They're hard, not impossible, so key sizes keep growing.
- **Q8: Why not symmetric crypto for everything?** The **key distribution problem**: both sides must already share the key. Sending it gives it to Eve, and meeting in person doesn't scale to every website. Also n users need n(n−1)/2 keys, and there's no non-repudiation.
- **Why not public-key for everything?** **Performance:** RSA is thousands of times slower than AES and handles at most 245 bytes per 2048-bit operation. So use **HYBRID**: RSA/DH protects a small K, and AES encrypts the bulk.
## Key concepts
| | Symmetric (AES) | Asymmetric (RSA/DH/ECC) |
|---|---|---|
| Keys | 1 shared | public "lock" + private "key" |
| Speed | fast | slow (thousands of times) |
| Key distribution | hard | nothing secret travels |
| Use | bulk data | key exchange, signatures |
- **DH:** 1976. Builds a shared key from public values only and **does not encrypt by itself**. Unauthenticated, so MITM is possible.
- **RSA:** 1977. Encrypt with the public key and only the owner decrypts; it can also sign. Security rests on factoring n = pq. Key sizes: 768 factored, 1024 weak, **2048 minimum**. Quantum breaks it.
- **ECC:** 256-bit ≈ RSA-3072. Examples: ECDH, ECDSA, Ed25519.
- **MITM ("most important slide"):**
  1. Bob asks for P_alice.
  2. Mallory sends P_mal instead.
  3. Bob sends AES(K, M) + RSA(P_mal, K).
  4. Mallory decrypts K, reads or edits M, then re-encrypts K with P_alice and forwards it.
  - C, I and A are all lost. The gap is between "**a** valid key" and "**Alice's** key". Crypto without authenticated key distribution = nothing.
  - Fix: verify the fingerprint out of band (the SSH prompt) or have a trusted third party sign it (CA / web of trust).
- **Hash:** any length in, fixed length out. Properties: deterministic, avalanche, collision-resistant; also preimage (one-way) and second-preimage resistant. **MD5 (128 bits) and SHA-1 (160 bits) are broken** (collisions found). SHA-256 is the default; SHA-3 is the backup.
| | Hash | HMAC | Signature |
|---|---|---|---|
| Key | none | shared K | private signs, public verifies |
| Integrity | accidental changes only | yes | yes |
| Authenticity | no | yes (to key holders) | yes |
| Non-repudiation | no | no | **yes** |
- **HMAC:** T = HMAC(K, M). An edited M′ fails the tag check. Use real HMAC; naive hash(key‖msg) is open to length extension.
- **Signature:** sign σ = E_S(H(M)) with the **PRIVATE** key; verify D_P(σ) == H(M). Encryption gives confidentiality but no authentication; a signature gives authentication + integrity but no confidentiality. Real protocols do both: **sign, then encrypt**.
- **Web of trust (PGP):** people sign each other's keys. No central authority; scales badly. **CAs:** about 200 roots ship in browsers. Chain: root → intermediate → site. Weakness: **any CA can issue a cert for any domain.** A self-signed cert gets a browser warning.
- **X.509 cert:** public key, CN/DNS name, validity dates, CA signature. You get one with keypair → CSR → CA signs.
- **TLS (SSL is insecure) handshake:**
  1. ClientHello (version, ciphers, nonce).
  2. Server sends its cert chain.
  3. ClientKeyExchange: PreMaster secret encrypted with the server's public key.
  4. Both derive K.
  5. ChangeCipherSpec, then Finished. After that everything is symmetric, so this is **hybrid encryption** in practice.
- **What the client checks:** DNS name = CN, not expired, valid CA signature, root trusted, not revoked.
- **Key compromise:** an attacker can MITM and decrypt recorded traffic. Defenses: expiration, plus revocation via **CRL** (a signed list of revoked serials) or **OCSP** (an online check). Ephemeral DH gives forward secrecy.

# 4. AUTHENTICATION
## Practice answers
- **Q11: Salting + hashing.**
  - **Why salt:** a plain hash is deterministic, so one precomputed wordlist or **rainbow table** cracks every user at every site, and identical passwords show identical hashes. A **salt** is random, per-user, and stored in the clear: hash(salt‖pw). Identical passwords then hash differently and **nothing can be precomputed**; the attacker must redo the wordlist per user (1,000 users = 14B hashes, not 14M). Salt does NOT slow down a single guess, so also use a **slow hash** (bcrypt/Argon2).
  - **User behaviors that make it worse:** (1) **weak or predictable passwords** (dictionary words, the "Word+Cap+digit+symbol" recipe like Computer3@) come early in the attacker's guessing order, so salt doesn't save them; (2) **reuse** means one leak enables **credential stuffing** at your bank or email ("the site that leaked is not the site that gets robbed"); (3) many users sharing a common password.
  - **Key suggestion:** use a **password manager** to generate long, random, **unique** passwords (or dice passphrases), plus a real second factor. Why: strength = how late you appear in the guessing order, and only randomness pushes you later. Uniqueness limits a breach to one site.
- **Q12: Local vs distributed.** **Local:** one machine stores its own credentials (/etc/shadow) and checks them itself. **Distributed:** many machines or services rely on a central authority (a KDC or IdP), and machines check **tickets or tokens** instead of holding the password file. That avoids out-of-sync copies and "5 places to steal from" (NIS) and keeps the password off the network. Cost: a single point of failure and a high-value target.
- **Q13: Improving Needham-Schroeder.** Kerberos added a **timestamp/expiry to the ticket**, {K, A, T}Kb: the service rejects old tickets, and clocks must agree within about 5 min. This defends against the **Denning-Sacco replay attack**: an attacker who stole an old session key K could replay the old ticket {K, A}Kb and answer B's challenge, because B can't tell how fresh the ticket is. (Nonces only protect A's freshness.)
- **Q14: Biometric drawbacks.**
  - **Not revocable:** a leaked fingerprint can't be changed (OPM: 5.6M sets).
  - **Probabilistic:** a similarity score, so FAR vs FRR is a trade-off and "no setting fixes both".
  - **Spoofable:** gelatin fingers, photos, masks, voice clones, deepfakes.
  - **Public:** your face and voice are visible every day.
  - **Can be compelled:** courts can order a finger unlock.
  - Use biometrics for local device unlock only.
- **Q14: How does the server send the TOTP?** **It doesn't.** At setup the server shows a secret K once, as a QR code. After that, both sides compute HMAC(K, floor(t/30)) mod 10^d independently: same secret + same clock = same code. Works offline.
- **Q14: Hardware key usability.** It **costs money, can be lost or forgotten**, and needs a backup or recovery path, which becomes a weaker side door. It also excludes some users.
- **Q16 (MCQ): crypt's 25 DES rounds → adding a work factor** (repeated hashing makes each guess cost more; also called key stretching). It is not salting; crypt has a separate 12-bit salt.
## Key concepts
- **AAA:** Authentication (who) → Authorization (what you may do) → Accounting (what you did). **A good secret is** unforgeable, unguessable, revocable.
| Factor | Examples | Weakness |
|---|---|---|
| Know | password, PIN, security question | guessable |
| Have | phone, card, key | lost or stolen in person |
| Are | finger, face | can't be changed |
- **MFA** needs factors from **different classes**: password + security question is still one factor. Location is a **signal**, not a factor.
| Storage | Problem |
|---|---|
| Plaintext | RockYou 2009: 32M passwords read straight out |
| Unsalted hash (MD5/SHA) | lookup or rainbow tables crack 60–70% in a day |
| Salted hash | no precomputation, but GPUs are fast (MD5 ≈ 220 GH/s; all 6-character passwords in about 3 s) |
| Slow hash (work factor) | **best practice** |
| Honeywords | decoy hashes; logging in with a decoy raises an alarm (Detect) |
- **Slow hashes:** **PBKDF2** (600k × SHA-256), **bcrypt** (cost c → 2^c rounds, ≥ 10; format $2b$12$<22-character salt><31-character hash>), **scrypt / Argon2id** (memory-hard, defeats GPUs; best). Tune to about 0.25 s per login. **Pepper:** a secret salt kept outside the DB. Shadow file IDs: $1$ MD5, $5$ SHA-256, $6$ SHA-512. Tools: john, hashcat.
- **Attacks:**
  - **Offline:** cracking a stolen file with dictionary, brute force, or rules/mangling. There's no lockout.
  - **Online:** guessing, **spraying** (one password across many accounts), **credential stuffing** (leaked pairs tried at other sites). Defenses: rate limiting, lockout, alerts.
  - **MFA push bombing:** keep sending prompts until the user taps Approve. **AiTM phishing:** relays the password and code live, then steals the session cookie.
- **Entropy:** each bit doubles the work, but only if the password is truly random. One dice word ≈ 12.9 bits.
- **NIST 800-63B:**
  - **Stop:** complexity rules, 90-day rotation, hints and security questions, paste blocking.
  - **Start:** minimum 8 characters, allow 64+, allow all characters, screen new passwords against breach lists, change only after a breach.
  - **AAL1** = one factor, **AAL2** = two factors, **AAL3** = hardware, phishing-resistant.
- **Password reset = side door** (attackers take the cheapest path):
  - Security questions are weak; the answers are public. Give fake ones and store them in the password manager.
  - Email or SMS codes are only as strong as the inbox or phone number (SIM swap).
  - Layered checks + second factor are best.
- **2FA, weakest to strongest:** **SMS** (deprecated; SIM swap) < **push** (bombing) < **TOTP app** (offline, but phishable since codes can be relayed) < **FIDO2/WebAuthn hardware key** (checks the site's real **origin**, so it is **phishing-resistant**; AAL3). **HOTP** = HMAC(K, counter). **Passkey:** a biometric unlocks a private key on the device; the server gets only a signature.
- **Needham-Schroeder (1978):** each party shares a long-term key with the KDC.
  1. A → KDC: A, B, N1.
  2. KDC → A: {N1, K, {K, A}Kb}Ka.
  3. A → B: {K, A}Kb (the ticket).
  4. B → A: {N2}K.
  5. A → B: {N2−1}K.
  - The password never crosses the network. Weakness: B can't check freshness, so replay works. Fix: timestamps.
- **Kerberos** (MIT Athena; the basis of Active Directory):
  - **Parts:** the KDC = **AS** (issues the **TGT**) + **TGS** (issues service tickets).
  - **Flow:** log in once → TGT → service tickets → **SSO** ("theme-park wristband"). Tickets expire; clocks must be within 5 min.
  - **Weaknesses:** the KDC is a single point of failure and the crown jewels; clock skew; **Kerberoasting** (request a service ticket and crack it offline; fix with long service-account passwords); **Golden Ticket** (steal the KDC key and forge any ticket; fix by rotating that key **twice**).
- **SSO / federated identity:** an IdP (Okta, Entra ID, Google) authenticates you once. **SAML** = a signed XML assertion. Gains: one password, one place for MFA and deprovisioning. Costs: compromise the IdP and you get every app, plus an outage single point of failure. **Golden SAML** forges assertions with the IdP's key.
- **OAuth 2.0 = AUTHORIZATION (delegation), not authentication:**
  - **Roles:** resource owner (you), client (the app), authorization server (Google), resource server (the API).
  - **Tokens:** scoped, short-lived (about 1 h) **bearer** tokens, "like cash, not a passport". A token is a capability.
  - **Auth code + PKCE flow:** the app sends a hashed verifier → you log in at Google and consent to a scope → a one-time code comes back → the app trades code + verifier for a token. A thief who has only the code gets nothing.
  - **OIDC = AUTHENTICATION** on top of OAuth: a signed **ID token (JWT)**. Check signature, issuer, audience, expiry, nonce. Using an access token as proof of identity is a bug.
  - **Consent phishing:** a malicious app gets real consent on the real Microsoft page. Password resets and MFA don't help; only **revoking the grant** does.
- **Zero Trust (NIST 800-207, BeyondCorp):**
  - **Why:** the perimeter is dead (cloud, remote work, attackers holding valid creds). **Never trust location**; verify every request. "Valid credentials must be needed but can never be enough."
  - **Tenets:** everything is a resource; secure every connection; access per resource, per session; dynamic policy (identity, device health, behavior); monitor devices; authenticate every time; collect telemetry.
  - **Components:** PE (policy engine) decides, PA (policy administrator) carries it out, PEP (enforcement point) blocks or allows. Outcomes: grant / deny / step-up.
  - **Principles:** least privilege, assume breach, microsegmentation, short-lived credentials, just-in-time admin.
  - **It is NOT:** "trust nothing" (you still trust the IdP), a product, or all-or-nothing. Critique: it concentrates risk in the IdP, and the telemetry doubles as surveillance.

# 5. ACCESS CONTROL
## Practice answers
- **Q15: Matrix → Unix.** Groups: **G1 = {U1, U2}**, **G2 = {U3, U4}**. U5 is in neither.
| File | Owner | Group | Bits | Octal |
|---|---|---|---|---|
| File1 | User4 (rw-) | G1 (rwx) | rw-rwxr-- | **674** |
| File2 | User3 (rwx) | G2 (rwx) | rwxrwxr-x | **775** |
| File3 | User1 | any | rwxrwxrwx | **777** |
- Why File1 works: it has 3 distinct sets (rwx U1/U2, rw- U4, r-- U3/U5) and there are 3 slots. The single-holder set (U4) must be the owner. The group having more than the owner is legal: Unix uses **only the first class that matches** (owner → group → other), so U4 gets rw-.
- Commands: `chown U4:G1 File1; chmod 674 File1`. Only root can chown.
- Caveat: "other" means every account on the system. If other users exist, File3 should be 770 with a group of all five users.
- **Method for any matrix:** per file, count distinct sets (--- counts).
  - 1 set → apply it to all slots.
  - 2 sets → one becomes "other"; the other goes to the owner (or owner + group).
  - 3 sets → one set must have exactly one holder (the owner); the others go to group and other.
  - 4+ sets, or no single-holder set → **can't be represented** (only 3 slots). Fix with **ACLs** or a new group.
  - Check across files that nobody who should get "other" rights is in that file's group. Octal: r = 4, w = 2, x = 1.
- **Q17 (MCQ): principal = You** ("the person asking"). The editor is the **subject** (the program acting for you). **Q18 (MCQ): object = myDay.txt** ("the thing the program wants").
- **Q19:**
  - **script.sh runs as Eve.** It has no setuid bit, and a program gets the rights of whoever **ran** it, not its owner (ambient authority); alice owning it doesn't matter. Linux also ignores setuid on scripts.
  - **myshell gives more privilege.** -rwsr-x--- root:staff: Eve is in staff, so group r-x lets her run it, and the **s** (setuid) means it runs with the **owner's (root's)** rights. That's a root shell, and root bypasses all checks. (Modern bash needs `-p` to keep the elevated euid.)
  - Also: script.sh is world-writable, so Eve can plant code that runs as alice the next time alice runs it.
## Key concepts
- **Principal** = the person asking. **Subject** = the program acting for them. **Object** = the file, socket or device. **Rights** = r/w/x. The question is always: who is this program working for, and is that person allowed? Attacks live in the gap between who asked and what ran (free-game.exe runs as justin and exfiltrates grades.txt).
- **Access control matrix (Lampson):** rows are subjects, columns are objects, cells hold rights. It's too big and sparse to store whole. A column stored with its object = **ACL**; a row stored with its subject = **capability**.
| | ACL | Capability |
|---|---|---|
| Stored with | the object (guest list on the door) | the subject (ticket, hotel key, file descriptor) |
| Good | easy to see who can access a file | no ambient authority, so it stops the confused deputy; scoped |
| Bad | "who can read payroll?" means checking every file | theft; delegation spreads it |
| Examples | Unix rwx, Windows ACLs, bucket and DB grants | file descriptors, OAuth tokens, app permissions, Linux CAP_* |
| Model | Who decides | Weakness |
|---|---|---|
| DAC | the owner | only 3 slots; owner or a Trojan can leak (cp + chmod) |
| MAC | the system (labels; SELinux) | rigid; covert channels |
| RBAC | central: users → roles → permissions; separation of duty | role explosion; access accumulates as people move |
| ABAC | attribute rules (role = Nurse AND ward matches AND on shift) | the policy becomes a program to test |
- **Unix basics:**
  - Each file has 1 owner, 1 group, and rwx bits for owner / group / other. Example: `-rw-r----- nsm tas`. Common modes: 644, 600, 755, 640.
  - **chmod:** owner only. **chgrp:** owner, but only into a group they belong to. **chown:** root only. A new file gets the creator's user and group. **Root skips all checks.**
  - **On a directory:** r = list, w = create/delete (needs x), x = enter.
  - **umask** subtracts bits: 022 gives 644 files and 755 directories.
- **Special bits:**
  - **setuid (4000):** runs as the file's owner. Shows as `s` in the owner x slot (`S` if x isn't set). Example: /usr/bin/passwd is -rwsr-xr-x root, so it can write /etc/shadow. Find them with `find / -perm -4000`. Never on scripts.
  - **setgid (2000):** runs as the file's group; on a directory, new files inherit the group.
  - **sticky (1000):** on a directory (/tmp, drwxrwxrwt), only a file's owner can delete it.
  - **Real uid** = who started the process. **Effective uid** = whose rights are checked; setuid changes it.
- **Ambient authority:** a program automatically uses all of its runner's rights without naming which one. (Otherwise running root's /bin/bash would make you root.)
- **Confused deputy:** turnin is setuid to nsm so students can submit. Mallory runs `turnin best_grade.txt project1/grades` and overwrites the grade file. The system checks the **deputy's** (nsm's) rights, not Mallory's. turnin has no bug; the problem is ambient authority. Blocklisting names fails (symlinks). The fix is **capabilities**. Classic version: a compiler tricked into writing over its billing file. **AI agents** are new confused deputies via prompt injection. The "lethal trifecta" is private data + untrusted text + a way out; the fix is least privilege.
- **BLP (confidentiality):** **no read up, no write down** (simple security property and *-property). Writing up is OK. Information flows only up. It protects secrets, not correctness, and **covert channels** still leak.
- **Biba (integrity):** **no read down, no write up**. Information flows only down. Windows integrity levels use no-write-up (a Low web page can't modify Medium files). Biba is BLP flipped.
- **Brewer-Nash / Chinese Wall:** company datasets are grouped into **conflict-of-interest classes** (Banks: Atlas, Beacon). **Read** is allowed if the company is already in your history or the class is untouched. **Write** is allowed only if read is allowed AND you haven't read unsanitized data from another company. Sanitized data is open to all. The walls are personal and depend on history. Example: after reading Atlas and Orion, Beacon is denied, Atlas is OK, and writing to Orion is denied.
- **Recap chain:** DAC isn't expressive enough → setuid adds power but creates the confused deputy → tokens fix that but can be stolen → RBAC/ABAC fix scale but roles explode → MAC stops owner leaks but is rigid and has covert channels.
