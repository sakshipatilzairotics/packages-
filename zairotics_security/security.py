from cryptography.fernet import Fernet
import hashlib
import secrets

# Generate encryption key 
key = Fernet.generate_key()
cipher = Fernet(key)


# DATE ENCRYPTION
def encrypt_data(text):
    encrypted = cipher.encrypt(text.encode())
    return encrypted


# DATA DECRYPTION
def decrypt_data(encrypted_text):
    decrypted = cipher.decrypt(encrypted_text)
    return decrypted.decode()


# HASHING UTILITY
def hash_text(text):
    return hashlib.sha256(text.encode()).hexdigest()


# TOKEN GENERATION
def generate_token():
    return secrets.token_hex(16)


# SECURE RANDOM STRING
def secure_random_string(length=16):
    return secrets.token_urlsafe(length)