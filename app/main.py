# ======================================================
# main.py
# Punto de entrada principal de la aplicación LastSecret
# SOLO TEXTO — SIN ARCHIVOS
# ======================================================

import time
import secrets
import base64

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.models import CreateSecretIn, SecretOut, RevealOut
from app.security import (
    generate_aes_key,
    encrypt_secret,
    decrypt_secret
)
from app.storage import (
    save_secret,
    get_secret,
    delete_secret
)

# ======================================================
# Inicialización
# ======================================================

app = FastAPI(
    title="LastSecret",
    description="API para compartir secretos temporales",
    version="0.3.0"
)

# ======================================================
# Archivos estáticos
# ======================================================

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

templates = Jinja2Templates(directory="app/templates")

# ======================================================
# FRONTEND
# ======================================================

@app.get("/", response_class=HTMLResponse)
def render_index(request: Request):

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "request": request
        }
    )


@app.get("/s/{sid}", response_class=HTMLResponse)
def render_reveal(request: Request, sid: str):

    return templates.TemplateResponse(
        request,
        "reveal.html",
        {
            "request": request,
            "sid": sid
        }
    )

# ======================================================
# API
# ======================================================

@app.post("/api/secrets", response_model=SecretOut)
def create_secret(inp: CreateSecretIn):

    if not inp.secret.strip():
        raise HTTPException(
            status_code=400,
            detail="El secreto no puede estar vacío"
        )

    sid = secrets.token_urlsafe(16)

    aes_key = generate_aes_key()

    ciphertext, nonce = encrypt_secret(
        aes_key,
        inp.secret
    )

    now = int(time.time())

    if inp.allow_multiple_reads:
        views_left = inp.max_views or 1
    else:
        views_left = 1

    payload = {
        "ciphertext": base64.b64encode(ciphertext).decode(),
        "nonce": base64.b64encode(nonce).decode(),
        "aes_key": base64.b64encode(aes_key).decode(),
        "created_at": now,
        "views_left": views_left,
        "allow_multiple_reads": inp.allow_multiple_reads
    }

    save_secret(
        sid=sid,
        payload=payload,
        ttl_seconds=inp.ttl_seconds
    )

    return SecretOut(
        id=sid,
        url=f"/s/{sid}",
        ttl_seconds=inp.ttl_seconds
    )


@app.post("/api/secrets/{sid}/reveal", response_model=RevealOut)
def reveal_secret(sid: str):

    data = get_secret(sid)

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Secreto no encontrado o expirado"
        )

    views_left = int(data.get("views_left", 0))

    allow_multiple = bool(
        data.get("allow_multiple_reads", False)
    )

    if views_left <= 0:
        delete_secret(sid)

        raise HTTPException(
            status_code=404,
            detail="Secreto sin vistas disponibles"
        )

    try:

        aes_key = base64.b64decode(data["aes_key"])
        nonce = base64.b64decode(data["nonce"])
        ciphertext = base64.b64decode(data["ciphertext"])

        secret_plain = decrypt_secret(
            aes_key,
            ciphertext,
            nonce
        )

    except Exception:

        delete_secret(sid)

        raise HTTPException(
            status_code=500,
            detail="Error al descifrar el secreto"
        )

    remaining = views_left - 1

    if not allow_multiple or remaining <= 0:

        delete_secret(sid)

    else:

        data["views_left"] = remaining

        save_secret(
            sid,
            data,
            ttl_seconds=None
        )

    return RevealOut(
        secret=secret_plain,
        views_left=max(remaining, 0)
    )