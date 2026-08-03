# URL Shortener API

Prototype of a URL shortener to practice **system design** patterns: hexagonal architecture, CQRS, pipeline of behaviors (logging, validation, caching) and cache-aside with Redis.

## Stack

- Python 3.12 · FastAPI
- SQLModel + Alembic · PostgreSQL
- Redis (cache-aside)
- dishka (dependency injection)

## Architecture

```
src/
├── core/                    # shared cross-cutting concerns
│   ├── application/         # pipeline + behaviors (logging, validation, cache)
│   ├── domain/              # domain exceptions
│   └── settings.py          # env config
└── shortener/
    ├── application/         # CQRS: commands and queries
    ├── domain/              # entity + abstractions (repository, hash generator)
    └── infrastructure/      # Postgres, Base62 hashing, models
```

Requests flow through a `Pipeline` of behaviors before reaching the handler:

- `POST /shorten` → Logging → Validation → handler
- `GET /{short_url}` → Logging → Validation → Cache → handler

## Run locally (uv)

```bash
cp .env.example .env          # adjust values
uv sync
uv run alembic upgrade head   # create tables
uv run uvicorn main:app --reload
```

## Run with Docker

```bash
cp .env.example .env
docker compose up --build
```

The API container runs the migrations automatically on startup.

## Endpoints

| Method | Path          | Description                       |
|---|---|---|
| POST   | `/shorten`    | Body `{"url": "https://..."}` → returns `{original_url, short_url, created_at}` |
| GET    | `/{short_url}`| 302 redirect to the original URL  |
| GET    | `/health`     | DB connectivity check             |
| GET    | `/docs`       | OpenAPI UI                        |

Example:

```bash
curl -X POST http://localhost:8000/shorten \
  -H 'Content-Type: application/json' \
  -d '{"url": "https://www.google.com"}'
```
