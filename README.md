
#  LastSecret

LastSecret es una aplicación web para compartir información sensible mediante enlaces temporales.

Cada secreto se cifra antes de almacenarse y solo puede recuperarse mientras cumpla las reglas definidas por su creador, como tiempo de vida y número máximo de visualizaciones.

El proyecto fue desarrollado como una demostración de arquitectura backend con FastAPI, Redis y criptografía moderna utilizando AES-256-GCM.

---

# Características

- Compartir secretos mediante enlaces únicos.
- Cifrado AES-256-GCM.
- Secretos almacenados temporalmente en Redis.
- Expiración automática mediante TTL.
- Límite configurable de visualizaciones.
- Eliminación automática después del último acceso.
- Frontend integrado desarrollado en HTML, CSS y JavaScript.
- Tema claro / oscuro.
- Descarga del secreto como archivo TXT.
- Copia rápida del enlace y del contenido.
- API REST desarrollada con FastAPI.
- Ejecución completa mediante Docker Compose.

---

# Tecnologías

## Backend

- Python 3.11
- FastAPI
- Pydantic
- Redis
- Cryptography
- Jinja2

## Frontend

- HTML5
- CSS3
- JavaScript (Vanilla)

## Infraestructura

- Docker
- Docker Compose

---

# Arquitectura

```

Usuario
│
▼
Frontend (HTML + CSS + JavaScript)
│
▼
FastAPI
│
├── Validación (Pydantic)
│
├── Cifrado AES-256-GCM
│
▼
Redis
(TTL + almacenamiento temporal)

````

---

# Funcionamiento

1. El usuario escribe un secreto.

2. Define:

* tiempo de vida
* número máximo de visualizaciones

3. El backend:

* genera una clave AES aleatoria
* cifra el secreto
* almacena únicamente el texto cifrado
* guarda el secreto temporalmente en Redis

4. Se genera un enlace único.

5. Cuando el destinatario abre el enlace:

* el secreto se descifra
* disminuye el contador de vistas
* cuando llega a cero, el secreto se elimina

Si el TTL expira, Redis elimina automáticamente el secreto.

---

# Estructura del proyecto

```
LastSecret/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── security.py
│   ├── storage.py
│   │
│   ├── static/
│   │   ├── style.css
│   │   └── script.js
│   │
│   └── templates/
│       ├── index.html
│       ├── reveal.html
│       └── expired.html
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# Instalación

## Requisitos

* Git
* Docker
* Docker Compose

---

## Clonar el proyecto

```bash
git clone https://github.com/TU-USUARIO/LastSecret.git

cd LastSecret
```

---

## Ejecutar

```bash
docker-compose up --build
```

La aplicación estará disponible en

```
http://localhost:8000
```

---

# API

## Crear secreto

```
POST /api/secrets
```

Ejemplo

```json
{
  "secret": "Mi información privada",
  "ttl_seconds": 3600,
  "allow_multiple_reads": true,
  "max_views": 3
}
```

Respuesta

```json
{
  "id": "...",
  "url": "/s/...",
  "ttl_seconds": 3600
}
```

---

## Revelar secreto

```
POST /api/secrets/{id}/reveal
```

Respuesta

```json
{
  "secret": "Mi información privada",
  "views_left": 2
}
```

---

# Seguridad

Cada secreto utiliza una clave AES independiente.

Características implementadas:

* AES-256-GCM
* Nonce aleatorio por secreto
* Identificadores URL-safe
* Eliminación automática por TTL
* Eliminación automática por límite de vistas
* Nunca se almacena el texto plano en Redis

---

# Estado del proyecto

Versión actual:

* Compartición de secretos de texto
* TTL configurable
* Múltiples visualizaciones
* Frontend funcional
* Dockerizado



# Autor

**Eduardo Muñoz**

Proyecto desarrollado como parte de mi portafolio de desarrollo Backend utilizando Python, FastAPI, Redis, Docker y criptografía aplicada.


``` (`index`, `reveal` y `expired`). Un proyecto con imágenes suele causar una mejor impresión que uno con solo texto.
```
