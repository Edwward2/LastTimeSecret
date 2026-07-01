"""
storage.py

Responsabilidad:
- Persistencia temporal de secretos usando Redis.
- Manejo de TTL (expiración automática).
- Serialización y deserialización segura de datos.
"""

import os
import json
import redis
from typing import Optional


# ======================================================
# Configuración de Redis

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# decode_responses=False → trabajamos explícitamente con bytes
redis_client = redis.Redis.from_url(
    REDIS_URL,
    decode_responses=False
)


# ======================================================
# Construye la clave Redis para un secreto.
def _build_key(sid: str) -> str:
    return f"secret:{sid}"


# ======================================================
# Operaciones de almacenamiento
def save_secret(
    sid: str,
    payload: dict,
    ttl_seconds: Optional[int] = None
) -> None:
    """
    Guarda un secreto en Redis.

    - Si ttl_seconds existe → SETEX
    - Si no → SET (sin expiración)

    """
    key = _build_key(sid)
    data = json.dumps(payload).encode("utf-8")

    if ttl_seconds is not None:
        redis_client.setex(key, ttl_seconds, data)
    else:
        redis_client.set(key, data)


def get_secret(sid: str) -> Optional[dict]:
    """
    Recupera un secreto desde Redis.

    Args:
        sid (str): Identificador único del secreto.

    Returns:
        dict | None
    """
    key = _build_key(sid)

    raw = redis_client.get(key)
    if raw is None:
        return None

    return json.loads(raw.decode("utf-8"))


def update_secret(sid: str, payload: dict) -> None:
    """
    Actualiza un secreto manteniendo el TTL original.
    """
    key = _build_key(sid)

    redis_client.set(
        key,
        json.dumps(payload).encode("utf-8"),
        keepttl=True
    )


def delete_secret(sid: str) -> None:
    """
    Elimina un secreto de Redis de forma manual.
    """
    key = _build_key(sid)
    redis_client.delete(key)
