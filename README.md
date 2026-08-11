# Agente IA Backend

Backend en FastAPI para un sistema de autenticación, gestión de usuarios y un endpoint de agente IA. El proyecto está preparado para ejecutarse con Docker Compose y PostgreSQL, con soporte para autenticación JWT y salud de la base de datos.

## Características

- API REST con FastAPI
- Autenticación JWT
- Registro y consulta de usuarios
- Endpoint de chat/agent
- Conexión a PostgreSQL y Redis
- Integración con Docker Compose
- Migraciones con Alembic

## Estructura del proyecto

```bash
app/
├── api/            # Endpoints de la API
├── agent/          # Lógica del agente
├── core/           # Configuración, JWT y seguridad
├── db/             # Conexión a base de datos
├── models/         # Modelos SQLAlchemy
├── schemas/        # Esquemas Pydantic
├── services/       # Lógica de negocio
``` 

## Requisitos

- Python 3.10+
- Docker Desktop
- Docker Compose

## Instalación

1. Clona el repositorio:

```bash
git clone <url-del-repositorio>
cd agente-ia-bck
```

2. Crea y activa un entorno virtual:

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

4. Copia el archivo de ejemplo de variables de entorno:

```bash
copy .env.example .env
```

5. Ajusta los valores en el archivo `.env` según tu entorno.

## Variables de entorno

Ejemplo de configuración:

```env
APP_ENV=development
APP_PORT=8000

POSTGRES_DB=agente_ia
POSTGRES_USER=postgres
POSTGRES_PASSWORD=****
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

DATABASE_URL=postgresql+psycopg://usuario:password@localhost:5432/agente_ia

REDIS_HOST=localhost
REDIS_PORT=6379

JWT_SECRET_KEY=tu_clave_secreta
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=60
```

## Ejecutar con Docker Compose

```bash
docker compose up -d
```

Esto levantará:

- PostgreSQL
- Redis
- pgAdmin en http://localhost:5050

## Ejecutar la API localmente

```bash
uvicorn app.main:app --reload
```

La API quedará disponible en:

- http://localhost:8000
- Documentación Swagger: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Endpoints principales

### Salud

- GET /health

### Autenticación

- POST /auth/login

### Usuarios

- POST /users/
- GET /users/me

### Agente

- POST /agent/chat

## Migraciones

Para aplicar migraciones con Alembic:

```bash
alembic upgrade head
```

## Notas

Este proyecto está en etapa inicial y su lógica del agente actualmente devuelve un mensaje de prueba. Puedes ampliarlo con integraciones reales de IA en el futuro.

## Autor

Iosef
