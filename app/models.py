# ======================================================
# models.py
# Contratos de entrada / salida (Pydantic)
# SOLO TEXTO — SIN ARCHIVOS

from pydantic import BaseModel, Field, constr
from typing import Optional


# ======================================================
# Modelo de entrada: Crear secreto
class CreateSecretIn(BaseModel):
    

    secret: constr(
        min_length=1,
        max_length=20_000
    ) = Field(
        ...,
        description="Contenido textual del secreto.",
        example="Mi contraseña súper secreta"
    )

    # TTL configurable (None = usar default del backend)
    ttl_seconds: Optional[int] = Field(
        None,
        ge=60,
        le=60 * 60 * 24 * 7,
        description="Tiempo de vida del secreto en segundos.",
        example=3600
    )

    # Permitir múltiples lecturas
    allow_multiple_reads: bool = Field(
        False,
        description="Permite múltiples lecturas del secreto."
    )

    # Máximo de vistas (solo relevante si allow_multiple_reads = True)
    max_views: Optional[int] = Field(
        1,
        ge=1,
        le=100,
        description="Cantidad máxima de vistas permitidas.",
        example=3
    )


# ======================================================
# Modelo interno: Secreto almacenado
# (NO se expone por la API) esta parte se peude omitir
class StoredSecret(BaseModel):
   

    ciphertext: str
    nonce: str
    aes_key: str

    created_at: int
    expires_at: Optional[int] = None

    views_left: int
    allow_multiple_reads: bool = False


# ======================================================
# Modelo de salida: Secreto creado
class SecretOut(BaseModel):
   

    id: str = Field(
        ...,
        description="Identificador único del secreto.",
        example="UqwCK9tl4iqMrh6mALc32w"
    )

    url: str = Field(
        ...,
        description="URL pública para revelar el secreto.",
        example="/s/UqwCK9tl4iqMrh6mALc32w"
    )

    ttl_seconds: Optional[int] = Field(
        None,
        description="Tiempo de vida efectivo del secreto.",
        example=3600
    )


# ======================================================
# Modelo de salida: Secreto revelado
class RevealOut(BaseModel):
    

    secret: str = Field(
        ...,
        description="Contenido textual del secreto."
    )

    views_left: int = Field(
        ...,
        description="Cantidad de vistas restantes.",
        example=0
    )


# ======================================================
# Modelo estándar de error
class ErrorOut(BaseModel):
    

    detail: str = Field(
        ...,
        description="Mensaje de error explicativo.",
        example="El secreto no existe o ya fue consumido."
    )
