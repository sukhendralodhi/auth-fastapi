from passlib.context import CryptContext

# Use bcrypt_sha256 to avoid the 72-byte password limitation inherent to bcrypt.
# It hashes the password with SHA256 first, then applies bcrypt.
pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password: str, hashed_password: str):
    return pwd_context.verify(password, hashed_password)