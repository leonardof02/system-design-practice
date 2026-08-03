FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir uv && \
    uv sync --frozen --no-dev

EXPOSE 8000

CMD ["sh", "-c", "uv run alembic upgrade head && uv run uvicorn main:app --host 0.0.0.0 --port 8000"]
