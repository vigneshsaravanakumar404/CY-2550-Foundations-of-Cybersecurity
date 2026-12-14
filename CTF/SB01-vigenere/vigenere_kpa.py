# Recover a Vigenere key from a known plaintext/ciphertext pair.
pt = open("pt.txt").read()
ct = open("ct.txt").read()
p = [ch for ch in pt.lower() if ch.isalpha()]
c = [ch for ch in ct.lower() if ch.isalpha()]

# Each key letter = (cipher letter - plain letter) mod 26
stream = "".join(chr((ord(y) - ord(x)) % 26 + ord("a")) for x, y in zip(p, c))
print("keystream:", stream[:60])

# The key is the shortest chunk that repeats to make the whole stream
n = next(n for n in range(1, len(stream) + 1)
         if all(stream[i] == stream[i % n] for i in range(len(stream))))
key = stream[:n]
print("key:", key, "| length:", n)

# Check: decrypt the ciphertext with the key and compare to the plaintext
out, j = [], 0
for ch in ct:
    if ch.isalpha():
        base = ord("A") if ch.isupper() else ord("a")
        out.append(chr((ord(ch) - base - (ord(key[j % n]) - ord("a"))) % 26 + base))
        j += 1
    else:
        out.append(ch)
print("decrypted:", "".join(out)[:60])
print("matches plaintext:", "".join(out) == pt)
