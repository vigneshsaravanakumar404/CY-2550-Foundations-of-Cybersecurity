"""
AES-256-GCM file encryption with a password.

Install:  py -m pip install cryptography

File layout:  MAGIC(5) | salt(16) | nonce(12) | ciphertext | tag(16)
"""
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

MAGIC = b"AESG1"
SALT_LEN, NONCE_LEN, TAG_LEN = 16, 12, 16
HEADER_LEN = len(MAGIC) + SALT_LEN + NONCE_LEN
CHUNK = 64 * 1024


def _derive_key(password: str, salt: bytes) -> bytes:
    # scrypt makes brute-forcing the password expensive
    return Scrypt(salt=salt, length=32, n=2**15, r=8, p=1).derive(password.encode())


def encrypt_file(in_path: str, out_path: str, password: str) -> None:
    salt = os.urandom(SALT_LEN)
    nonce = os.urandom(NONCE_LEN)
    key = _derive_key(password, salt)
    header = MAGIC + salt + nonce

    enc = Cipher(algorithms.AES(key), modes.GCM(nonce)).encryptor()
    enc.authenticate_additional_data(header)  # header is tamper-protected too

    with open(in_path, "rb") as fin, open(out_path, "wb") as fout:
        fout.write(header)
        while chunk := fin.read(CHUNK):
            fout.write(enc.update(chunk))
        fout.write(enc.finalize())
        fout.write(enc.tag)


def decrypt_file(in_path: str, out_path: str, password: str) -> None:
    tmp_path = out_path + ".part"
    try:
        with open(in_path, "rb") as fin:
            header = fin.read(HEADER_LEN)
            if len(header) != HEADER_LEN or not header.startswith(MAGIC):
                raise ValueError("Not a file produced by encrypt_file")
            salt = header[len(MAGIC):len(MAGIC) + SALT_LEN]
            nonce = header[len(MAGIC) + SALT_LEN:]

            fin.seek(-TAG_LEN, os.SEEK_END)
            ct_end = fin.tell()
            tag = fin.read(TAG_LEN)
            fin.seek(HEADER_LEN)

            key = _derive_key(password, salt)
            dec = Cipher(algorithms.AES(key), modes.GCM(nonce, tag)).decryptor()
            dec.authenticate_additional_data(header)

            remaining = ct_end - HEADER_LEN
            with open(tmp_path, "wb") as fout:
                while remaining > 0:
                    chunk = fin.read(min(CHUNK, remaining))
                    remaining -= len(chunk)
                    fout.write(dec.update(chunk))
                dec.finalize()  # raises InvalidTag on wrong password or tampering
        os.replace(tmp_path, out_path)  # only publish output once verified
    except Exception:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


if __name__ == "__main__":
    import getpass, sys

    if len(sys.argv) != 4 or sys.argv[1] not in ("enc", "dec"):
        print("Usage: py aes_file.py enc|dec <input> <output>")
        sys.exit(1)
    pw = getpass.getpass("Password: ")
    (encrypt_file if sys.argv[1] == "enc" else decrypt_file)(sys.argv[2], sys.argv[3], pw)
