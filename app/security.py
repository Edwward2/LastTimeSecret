# ======================================================
# security.py
# Criptografía pura para LastSecret
# ======================================================

import os
import base64
import secrets
import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


# ======================================================
# Generación de IDs seguros (URL-safe)
def generate_secure_id() -> str:
    """Genera un identificador seguro y URL-safe."""
    return secrets.token_urlsafe(32)


# ======================================================
# Generación de clave AES base
def generate_aes_key() -> bytes:
    """Genera una clave AES de 256 bits."""
    return os.urandom(32)


# ======================================================
# Derivación de clave (preparado para passphrase futura)
def derive_key(
    base_key: bytes,
    salt: bytes,
    length: int = 32
) -> bytes:
    """
    Deriva una clave segura a partir de una clave base usando HKDF.
    """
    hkdf = HKDF(
        algorithm=hashes.SHA256(),
        length=length,
        salt=salt,
        info=b"lastsecret-derive-key",
    )
    return hkdf.derive(base_key)


# ======================================================
# Derivación de clave desde contraseña (futuro)
def derive_key_from_password(
    password: str,
    salt: bytes,
    iterations: int = 100_000
) -> bytes:
    """
    Deriva una clave AES desde una contraseña usando PBKDF2.
    """
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=iterations,
    )
    return kdf.derive(password.encode("utf-8"))


# ======================================================
# Encriptar secreto (AES-GCM)
def encrypt_secret(
    aes_key: bytes,
    secret: str
) -> tuple[bytes, bytes]:
    """
    Encripta un secreto usando AES-GCM.
    """
    nonce = os.urandom(12)
    aesgcm = AESGCM(aes_key)
    ciphertext = aesgcm.encrypt(
        nonce,
        secret.encode("utf-8"),
        None
    )
    return ciphertext, nonce


# ======================================================
# Desencriptar secreto
def decrypt_secret(
    aes_key: bytes,
    ciphertext: bytes,
    nonce: bytes
) -> str:
    """
    Desencripta un secreto cifrado con AES-GCM.
    """
    aesgcm = AESGCM(aes_key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)
    return plaintext.decode("utf-8")


# ======================================================
# Hash de verificación (integridad)
def generate_integrity_hash(secret: str) -> str:
    """Genera un hash SHA-256 del secreto."""
    return hashlib.sha256(
        secret.encode("utf-8")
    ).hexdigest()


# ======================================================
# Helpers Base64 (serialización segura)
def encode_base64(data: bytes) -> str:
    """Convierte bytes a Base64 string."""
    return base64.b64encode(data).decode("utf-8")


def decode_base64(data: str) -> bytes:
    """Convierte Base64 string a bytes."""
    return base64.b64decode(data)
