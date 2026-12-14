"""
fixed_crypto.py: hardened version of ai_crypto.py (CY2550 Project 2, Part 7.3).

AES-256-GCM file encryption with a password-derived key.

File layout (all of it is authenticated; the header is GCM associated data):

    MAGIC(5) | log2_n(1) | r(1) | p(1) | salt(16) | nonce(12) | ciphertext | tag(16)

Changes from ai_crypto.py (see answers.md 7.3 for the reasoning):
  F1  Reject empty/short passwords.
  F2  Stronger scrypt cost (N=2**17), and the cost parameters are stored in the
      authenticated header so they can be raised later without breaking old files.
  F3  Every output (ciphertext and plaintext) is written to a private 0600 temp file
      created with O_EXCL in the destination directory, then atomically renamed.
  F4  Encrypting a file onto itself can no longer destroy it (the input is read
      fully before the destination is replaced; same-file paths are refused).
  F5  The temp file is removed on *any* exit, including Ctrl-C (BaseException), so
      unauthenticated plaintext never survives an interrupted decrypt.
  F6  Temp names are random and created exclusively, so a pre-planted symlink at a
      predictable "<out>.part" path cannot redirect the write.

Usage:  python3 fixed_crypto.py enc|dec <input> <output>
"""
import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

MAGIC = b"AESG2"
SALT_LEN, NONCE_LEN, TAG_LEN = 16, 12, 16
PARAMS_LEN = 3                      # log2(N), r, p: one byte each
HEADER_LEN = len(MAGIC) + PARAMS_LEN + SALT_LEN + NONCE_LEN
CHUNK = 64 * 1024
MIN_PASSWORD_LEN = 12

# scrypt cost: N=2**17, r=8 -> 128 MiB and ~0.4 s per guess (OWASP minimum).
DEFAULT_LOG2_N, DEFAULT_R, DEFAULT_P = 17, 8, 1
# Upper bounds on header-supplied cost: a malicious header can force at most
# N=2**18, r=8 (256 MiB, about 1 s) before the tag check rejects it.
MAX_LOG2_N, MAX_R, MAX_P = 18, 8, 1


def _derive_key(password: str, salt: bytes, log2_n: int, r: int, p: int) -> bytes:
    return Scrypt(salt=salt, length=32, n=2**log2_n, r=r, p=p).derive(password.encode())


def _check_password(password: str) -> None:
    if len(password) < MIN_PASSWORD_LEN:
        raise ValueError(f"password must be at least {MIN_PASSWORD_LEN} characters")


def _private_tempfile(out_path: str):
    """Create a fresh 0600 file next to out_path; O_EXCL refuses existing paths and symlinks."""
    directory = os.path.dirname(os.path.abspath(out_path))
    while True:
        tmp = os.path.join(directory, f".{os.path.basename(out_path)}.{secrets.token_hex(8)}.tmp")
        try:
            fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
        except FileExistsError:
            continue
        return tmp, os.fdopen(fd, "wb")


def _refuse_same_file(in_path: str, out_path: str) -> None:
    if os.path.exists(out_path) and os.path.samefile(in_path, out_path):
        raise ValueError("input and output are the same file")


def encrypt_file(in_path: str, out_path: str, password: str) -> None:
    _check_password(password)
    _refuse_same_file(in_path, out_path)
    salt = os.urandom(SALT_LEN)
    nonce = os.urandom(NONCE_LEN)
    key = _derive_key(password, salt, DEFAULT_LOG2_N, DEFAULT_R, DEFAULT_P)
    header = MAGIC + bytes([DEFAULT_LOG2_N, DEFAULT_R, DEFAULT_P]) + salt + nonce

    enc = Cipher(algorithms.AES(key), modes.GCM(nonce)).encryptor()
    enc.authenticate_additional_data(header)

    fin = open(in_path, "rb")  # open the input first so a bad path leaves no temp file
    try:
        tmp, fout = _private_tempfile(out_path)
    except BaseException:
        fin.close()
        raise
    try:
        with fin, fout:
            fout.write(header)
            while chunk := fin.read(CHUNK):
                fout.write(enc.update(chunk))
            fout.write(enc.finalize())
            fout.write(enc.tag)
            fout.flush()
            os.fsync(fout.fileno())
        os.replace(tmp, out_path)
    except BaseException:
        if os.path.lexists(tmp):
            os.remove(tmp)
        raise


def decrypt_file(in_path: str, out_path: str, password: str) -> None:
    _refuse_same_file(in_path, out_path)
    with open(in_path, "rb") as fin:
        header = fin.read(HEADER_LEN)
        if len(header) != HEADER_LEN or not header.startswith(MAGIC):
            raise ValueError("Not a file produced by encrypt_file")
        log2_n, r, p = header[len(MAGIC):len(MAGIC) + PARAMS_LEN]
        if not (1 <= log2_n <= MAX_LOG2_N and 1 <= r <= MAX_R and 1 <= p <= MAX_P):
            raise ValueError("unsupported scrypt parameters in header")
        salt_start = len(MAGIC) + PARAMS_LEN
        salt = header[salt_start:salt_start + SALT_LEN]
        nonce = header[salt_start + SALT_LEN:]

        size = os.fstat(fin.fileno()).st_size
        if size < HEADER_LEN + TAG_LEN:
            raise ValueError("file is truncated")
        fin.seek(size - TAG_LEN)
        tag = fin.read(TAG_LEN)
        fin.seek(HEADER_LEN)

        key = _derive_key(password, salt, log2_n, r, p)
        dec = Cipher(algorithms.AES(key), modes.GCM(nonce, tag)).decryptor()
        dec.authenticate_additional_data(header)

        tmp, fout = _private_tempfile(out_path)
        try:
            with fout:
                remaining = size - TAG_LEN - HEADER_LEN
                while remaining > 0:
                    chunk = fin.read(min(CHUNK, remaining))
                    remaining -= len(chunk)
                    fout.write(dec.update(chunk))
                dec.finalize()  # raises InvalidTag on wrong password or tampering
                fout.flush()
                os.fsync(fout.fileno())
            os.replace(tmp, out_path)  # publish only verified plaintext
        except BaseException:      # includes KeyboardInterrupt / SystemExit
            if os.path.lexists(tmp):
                os.remove(tmp)
            raise


if __name__ == "__main__":
    import getpass, sys

    if len(sys.argv) != 4 or sys.argv[1] not in ("enc", "dec"):
        print("Usage: python3 fixed_crypto.py enc|dec <input> <output>")
        sys.exit(1)
    pw = getpass.getpass("Password: ")
    if sys.argv[1] == "enc" and getpass.getpass("Confirm password: ") != pw:
        print("Passwords do not match")
        sys.exit(1)
    (encrypt_file if sys.argv[1] == "enc" else decrypt_file)(sys.argv[2], sys.argv[3], pw)
