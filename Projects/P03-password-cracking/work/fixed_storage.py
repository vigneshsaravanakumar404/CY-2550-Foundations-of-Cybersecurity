import bcrypt


def hash_password(password: str) -> str:
    """Hash a plaintext password using bcrypt with a random salt."""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(password: str, stored_hash: str) -> bool:
    """Return True if password matches the stored bcrypt hash, False otherwise."""
    return bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8"))
