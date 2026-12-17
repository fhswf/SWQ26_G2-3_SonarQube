# Korrekturen von TNKR

import secrets
from hashlib import scrypt


def hash_password(password: str):
    salt = secrets.token_bytes(16)
    digest = scrypt(password.encode(), salt=salt, n=2**17, r=8, p=1,
                    maxmem=256 * 1024 * 1024, dklen=32)
    return salt, digest
