# Practical 2

> Copied from Canvas (CY 2550, Fall 2026). Course-staff text; links point to the original Canvas/course resources.

## Canvas assignment: Practical 02

Due: 2026-10-08 · Points: 13.0 · [Canvas link](https://northeastern.instructure.com/courses/261778/assignments/3520785)

**CY2550 Lab / Practical 02: The Signal Station (13 points)**

In this lab you'll put the Project 2 skills to work: figuring out how data was encoded, spotting ECB mode in ciphertext, and decrypting a message with GPG. You'll do the decoding in CyberChef, the same tool you used for the Part 6 puzzles, and everything else in the terminal. Keep CyberChef open in your browser while you work: https://gchq.github.io/CyberChef/

Getting started

Log in to the lab machine and go to ~/practical2b/. You can read everything in there, but you can't change the files in dispatch/ or the ones already in recover/ (and you won't need to).

Each of you gets your own tokens, so comparing answers with a classmate won't help.

You'll put your answers in two files in ~/practical2b/. Answers for A1 through A8 and B3 go in answers.txt, one per line:

A1: 0123456789abcdef
A2: 0123456789abghjj
...
B3: <your answer>

Capitalization and extra spaces don't matter. The written answers for B1, B2, B4, and B5 go in short_answers.txt.

In the terminal you'll use cat, od, tr, fold, sort, uniq, and gpg.

Part A: Dispatch Triage (8 points)

The dispatch/ folder has eight files, and nobody is going to tell you how each one was encoded. Some of them hide a SIGNAL TOKEN. Two contain nothing but a password hash, and two are encrypted binary data. Part of the job is working out which is which.

A SIGNAL TOKEN is 16 hex characters (0-9 and a-f) that follows the label "SIGNAL TOKEN:" once a file is decoded. Submit just the 16 characters, without the label.

Start by looking at each file with cat dispatch/<filename>. When you want to decode one, copy its contents from the terminal, paste them into CyberChef's Input box, and build a recipe by dragging operations from the list on the left into the Recipe column. The output updates as you go.

A1. (1 pt) Recover the SIGNAL TOKEN from dispatch/dispatch-0N. (find it in questions.txt)

A2. (1 pt) Recover the SIGNAL TOKEN from dispatch/dispatch-0N.(find it in questions.txt)

A3. (1 pt) Recover the SIGNAL TOKEN from dispatch/dispatch-0N.(find it in questions.txt)

A4. (1 pt) Two of the dispatch files hold only password hashes. Give the filename of the one that is an NTLM hash (for example, dispatch-0X). NTLM hashes appear in Windows credential-dump format, username:RID:LMhash:NThash:::, and when LM is disabled, the LM field is always aad3b435b51404eeaad3b435b51404ee.

A5. (1 pt) Import the relay public key and look at your keyring:

gpg --import recover/relay_pub.asc
gpg --list-keys

What email address is listed for the relay key? Copy it exactly, but leave off the < > brackets.

A6. (1 pt) Two dispatch files hold the same plaintext, encrypted with the same AES key in two different block-cipher modes. Give the filename of the one encrypted in ECB mode. Do this one in the terminal, not CyberChef. Part 1.3 of Project 2 is a good place to start.

A7. (1 pt) How many distinct 16-byte blocks does that ECB file contain?

A8. (1 pt) How many times does its most frequent 16-byte block appear?

Keep in mind that a 16-byte block is 32 hex characters. Look at one file at a time, and make sure you're seeing all of the output before you count for A7.

Part B: Recover and Reason (5 points)

B3 is done in the terminal and its answer goes in answers.txt. B1, B2, B4, and B5 are short written answers for short_answers.txt. Put each one under its label, like this:

B1:
Your answer here.

Two or three sentences is plenty. Something vague like "encryption is secure," or a restatement of the question, won't earn credit.

B1. (1 pt) In symmetric encryption, both people use the same secret key. Suppose two people want to talk securely for the first time, and the only channel they have is insecure. What is the fundamental security challenge this creates? Identify the specific problem, not just "they need to share the key."

B2. (1 pt) RSA and other asymmetric algorithms can mathematically encrypt any data, yet they're almost never used to encrypt large files directly. Explain why asymmetric encryption is impractical for bulk data and what property of the algorithm causes this limitation.

B3. (1 pt, terminal) The file recover/incoming.asc was encrypted with the relay public key, so you'll need the relay private key to read it. Start by importing it:

gpg --import recover/relay_priv.asc

A box will pop up asking for a passphrase. Type cy2550. Nothing shows on screen as you type, which is normal. Then decrypt the message:

gpg --decrypt recover/incoming.asc

It may ask for the passphrase again; it's the same one. Put the SIGNAL TOKEN you find in answers.txt as B3.

If gpg says "no secret key," the private key didn't import. Most likely you imported relay_pub.asc instead of relay_priv.asc, or you cancelled the passphrase box, so run the import again. If the passphrase box never shows up or your terminal seems to hang, add --pinentry-mode loopback to both commands:

gpg --pinentry-mode loopback --import recover/relay_priv.asc
gpg --pinentry-mode loopback --decrypt recover/incoming.asc

B4. (1 pt) Hybrid encryption, which GPG and TLS both use, encrypts the message with a randomly generated symmetric session key, then encrypts that session key asymmetrically for the recipient. Why not just encrypt the entire message asymmetrically? Identify what each layer contributes.

B5. (1 pt) Alice wants to send Bob a message that (a) only Bob can read, and (b) proves it came from Alice. She has her own key pair and Bob's public key. Describe the two separate cryptographic operations she must perform and which key she uses for each.

Before you submit

Check that answers.txt has A1 through A8 and B3 on separate lines and that short_answers.txt has B1, B2, B4, and B5 under their labels. Make sure each token is exactly 16 hex characters with no label, and that filenames are just the name (like dispatch-0X) rather than a full path.
