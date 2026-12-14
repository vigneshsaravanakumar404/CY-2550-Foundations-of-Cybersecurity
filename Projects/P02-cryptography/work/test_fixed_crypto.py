"""Regression checks for fixed_crypto.py (Part 7.3). Run: python3 test_fixed_crypto.py  (Linux/WSL)"""
# Re-run every defect probe against fixed_crypto.py; each must now PASS.
import os, sys, stat, time, tempfile, shutil, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixed_crypto as F

W = tempfile.mkdtemp(); os.chdir(W); os.umask(0o022)
open("plain.txt", "wb").write(b"top secret payroll data\n" * 1000 + os.urandom(200_000))
ORIG = open("plain.txt", "rb").read()
PW = "correct horse battery staple"
results = []
def check(name, ok):
    results.append(ok); print(("PASS " if ok else "FAIL ") + name)
def raises(fn, *a):
    try: fn(*a); return None
    except BaseException as e: return e
def no_temp_left(): return not glob.glob(".*.tmp")

F.encrypt_file("plain.txt", "c.bin", PW)
F.decrypt_file("c.bin", "out.txt", PW)
check("round trip (binary + text, 224 KB, multi-chunk)", open("out.txt", "rb").read() == ORIG)
a = open("c.bin", "rb").read()
F.encrypt_file("plain.txt", "c2.bin", PW)
check("fresh salt+nonce each run", open("c2.bin", "rb").read()[8:36] != a[8:36])
check("scrypt params stored in header (log2N=17,r=8,p=1)", a[5:8] == bytes([17, 8, 1]))
for label, pw, pos in [("wrong password", "wrong password!!", None),
                       ("flipped ciphertext byte", PW, 100),
                       ("flipped header byte (AAD)", PW, 10),
                       ("flipped tag byte", PW, len(a) - 1)]:
    b = bytearray(a)
    if pos is not None: b[pos] ^= 1
    open("t.bin", "wb").write(b)
    e = raises(F.decrypt_file, "t.bin", "t.out", pw)
    check(f"{label} rejected ({type(e).__name__}), no output/temp left",
          e is not None and not os.path.exists("t.out") and no_temp_left())
open("short.bin", "wb").write(a[:40])
check("truncated file rejected", isinstance(raises(F.decrypt_file, "short.bin", "s.out", PW), ValueError))
b = bytearray(a); b[5] = 40; open("dos.bin", "wb").write(b)
check("absurd scrypt N in header rejected before KDF", isinstance(raises(F.decrypt_file, "dos.bin", "d.out", PW), ValueError))
for i, v, what in [(5, 19, "N=2**19"), (6, 9, "r=9"), (7, 2, "p=2")]:
    b = bytearray(a); b[i] = v; open("cap.bin", "wb").write(b)
    check(f"header cost above cap ({what}) rejected before KDF",
          isinstance(raises(F.decrypt_file, "cap.bin", "cap.out", PW), ValueError))
e = raises(F.encrypt_file, "does-not-exist.txt", "m.bin", PW)
check("missing input -> FileNotFoundError, no temp file left", isinstance(e, FileNotFoundError) and no_temp_left())

# F1
check("F1 empty password refused", isinstance(raises(F.encrypt_file, "plain.txt", "e.bin", ""), ValueError))
check("F1 short password refused", isinstance(raises(F.encrypt_file, "plain.txt", "e.bin", "hunter2"), ValueError))
# F2
t = time.perf_counter(); F._derive_key("x", os.urandom(16), 17, 8, 1); dt = time.perf_counter() - t
print(f"     scrypt now {dt:.3f}s/guess, {128*8*2**17//2**20} MiB")
check("F2 KDF at least 3x slower than original (0.106s)", dt > 0.3)
# F3
check("F3 decrypted output is 0600", stat.S_IMODE(os.stat("out.txt").st_mode) == 0o600)
check("F3 ciphertext output is 0600", stat.S_IMODE(os.stat("c.bin").st_mode) == 0o600)
# F4
shutil.copy("plain.txt", "inplace.txt")
e = raises(F.encrypt_file, "inplace.txt", "inplace.txt", PW)
check("F4 in-place encrypt refused, original intact",
      isinstance(e, ValueError) and open("inplace.txt", "rb").read() == ORIG)
# F5: Ctrl-C right before the tag check, on attacker-modified ciphertext
b = bytearray(a); b[200] ^= 0xFF; open("tampered.bin", "wb").write(b)
real = F.Cipher
class Boom:
    def __init__(self, *x, **k): self.c = real(*x, **k)
    def decryptor(self):
        d = self.c.decryptor()
        class D:
            def authenticate_additional_data(s, x): d.authenticate_additional_data(x)
            def update(s, x): return d.update(x)
            def finalize(s): raise KeyboardInterrupt
        return D()
F.Cipher = Boom
e = raises(F.decrypt_file, "tampered.bin", "victim.txt", PW)
F.Cipher = real
check("F5 Ctrl-C mid-decrypt leaves no unverified plaintext",
      isinstance(e, KeyboardInterrupt) and not os.path.exists("victim.txt") and no_temp_left())
# F6
open("important.txt", "w").write("do not overwrite\n")
os.symlink("important.txt", "x.out.part")
F.decrypt_file("c.bin", "x.out", PW)
check("F6 planted symlink at old .part path ignored; target untouched",
      open("important.txt").read() == "do not overwrite\n" and open("x.out", "rb").read() == ORIG)

shutil.rmtree(W)
print(f"\n{sum(results)}/{len(results)} passed; cleanup ok: {not os.path.exists(W)}")
sys.exit(0 if all(results) else 1)
