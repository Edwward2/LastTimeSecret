## LastSecret

Clon funcional inspirado en OneTimeSecret, desarrollado como proyecto de aprendizaje y portafolio, incorporando mejoras y funcionalidades propias.

Aplicación web para compartir información sensible mediante enlaces temporales y cifrados. Cada secreto se cifra antes de almacenarse y puede configurarse con un tiempo de expiración y un número máximo de visualizaciones. Al cumplirse cualquiera de las condiciones, el secreto deja de estar disponible.

El proyecto fue desarrollado para practicar desarrollo backend, APIs REST, almacenamiento temporal, seguridad y despliegue mediante Docker, utilizando FastAPI, Redis y AES-256-GCM.

## Funcionalidades

* Creación de secretos mediante enlaces únicos.
* Cifrado **AES-256-GCM**.
* Almacenamiento temporal utilizando Redis.
* TTL configurable.
* Límite de visualizaciones.
* Eliminación automática del secreto.
* API REST con FastAPI.
* Frontend HTML, CSS y JavaScript.
* Docker Compose para ejecución local.

## Tecnologías

**Backend**

* Python
* FastAPI
* Pydantic
* Redis
* Cryptography

**Frontend**

* HTML5
* CSS3
* JavaScript

**Infraestructura**

* Docker
* Docker Compose

## Arquitectura

```text
Usuario
   │
   ▼
Frontend
HTML / CSS / JavaScript
   │
   ▼
FastAPI
   │
   ├── Validación
   ├── Cifrado AES-256-GCM
   │
   ▼
Redis
TTL + almacenamiento temporal
```

## Flujo principal

1. El usuario crea un secreto y define su duración y límite de visualizaciones.
2. FastAPI cifra el contenido.
3. El secreto cifrado se almacena temporalmente en Redis.
4. Se genera un enlace único.
5. El destinatario accede mediante el enlace.
6. El sistema valida las condiciones y permite revelar el contenido.
7. Al expirar el TTL o alcanzar el límite de visualizaciones, el secreto deja de estar disponible.

## API principal

### Crear secreto

```http
POST /api/secrets
```

```json
{
  "secret": "Mi información privada",
  "ttl_seconds": 3600,
  "allow_multiple_reads": true,
  "max_views": 3
}
```

### Revelar secreto

```http
POST /api/secrets/{id}/reveal
```

## Seguridad

* AES-256-GCM.
* Nonce independiente por secreto.
* Identificadores URL-safe.
* TTL gestionado mediante Redis.
* Eliminación por límite de visualizaciones.
* El contenido en texto plano no se almacena directamente en Redis.

## Ejecución

### Requisitos

* Git
* Docker
* Docker Compose

```bash
git clone https://github.com/Edwward2/LastSecret.git
cd LastSecret
docker compose up --build
```

Aplicación disponible en:

```text
http://localhost:8000
```

## Qué demuestra este proyecto

Este proyecto forma parte de mi portafolio de desarrollo y demuestra experiencia práctica en:

* Desarrollo de APIs REST.
* Python y FastAPI.
* Integración con Redis.
* Manejo de datos temporales.
* Conceptos de seguridad y cifrado.
* Desarrollo frontend básico.
* Dockerización y despliegue local.
* Diseño de una aplicación backend completa.

## Autor

**Eduardo Muñoz**

Ingeniero en Informática | Automatización · Datos · IA Aplicada
