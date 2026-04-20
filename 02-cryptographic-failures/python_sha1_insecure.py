# Insecure: Uses SHA-1 (fast, deprecated, no salt)

import hashlib

def hash_password(password):
    return hashlib.sha1(password.encode()).hexdigest()
