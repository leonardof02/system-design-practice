import json
import logging
import sys
import uuid

from core.application.behaviors.logging_behavior import request_id_var
from core.application.pipeline import Pipeline
from core.application.validation import ValidationError
from core.domain.exceptions import DomainError
from dishka import make_container
from dishka.integrations.fastapi import FromDishka, setup_dishka, DishkaSyncRoute
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse
from shortener.application.commands.shorten_url import ShortenUrlCommand
from shortener.application.queries.redirect_url import RedirectUrlQuery
from shortener.di import (
    DatabaseProvider,
    HashGeneratorProvider,
    RedisCacheProvider,
    RedirectUrlQueryHandlerProvider,
    ShortenUrlCommandHandlerProvider,
    UrlRepositoryProvider,
)
from sqlmodel import Session, select

from core.di import SettingsProvider

app = FastAPI()

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    stream=sys.stdout,
)

logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)


@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    rid = request.headers.get("X-Request-ID", uuid.uuid4().hex[:8])
    request_id_var.set(rid)
    logger = logging.getLogger("url_shortener.http")
    logger.info(
        json.dumps(
            {
                "event": "request.start",
                "request_id": rid,
                "method": request.method,
                "path": request.url.path,
            }
        )
    )
    response = await call_next(request)
    logger.info(
        json.dumps(
            {
                "event": "request.end",
                "request_id": rid,
                "status": response.status_code,
            }
        )
    )
    response.headers["X-Request-ID"] = rid
    return response


app.router.route_class = DishkaSyncRoute

container = make_container(
    SettingsProvider(),
    DatabaseProvider(),
    RedisCacheProvider(),
    UrlRepositoryProvider(),
    HashGeneratorProvider(),
    ShortenUrlCommandHandlerProvider(),
    RedirectUrlQueryHandlerProvider(),
)

setup_dishka(container, app)


@app.exception_handler(DomainError)
async def domain_error_handler(
    request: Request, exc: DomainError
) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "type": f"https://tools.ietf.org/html/rfc9457",
            "title": exc.__class__.__name__,
            "status": exc.status_code,
            "detail": str(exc),
            "instance": str(request.url),
        },
    )


@app.exception_handler(RequestValidationError)
async def fastapi_validation_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={
            "type": "https://tools.ietf.org/html/rfc9457",
            "title": "Validation Error",
            "status": 422,
            "detail": "One or more validation errors occurred.",
            "instance": str(request.url),
            "errors": [
                {
                    "field": ".".join(str(l) for l in err["loc"]),
                    "detail": err["msg"],
                    "code": err.get("type", "invalid"),
                }
                for err in exc.errors()
            ],
        },
    )


@app.exception_handler(ValidationError)
async def validation_error_handler(
    request: Request, exc: ValidationError
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={
            "type": "https://tools.ietf.org/html/rfc9457",
            "title": "Validation Error",
            "status": 422,
            "detail": "One or more validation errors occurred.",
            "instance": str(request.url),
            "errors": exc.errors,
        },
    )


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/health")
def health_check(db: FromDishka[Session]):
    db.exec(select(1))
    return {"status": "ok", "db": "ok"}


@app.post("/shorten")
def shorten_url(command: ShortenUrlCommand, pipeline: FromDishka[Pipeline[ShortenUrlCommand]]):
    return pipeline.handle(command)


@app.get("/{short_url}")
def redirect_to_url(short_url: str, pipeline: FromDishka[Pipeline[RedirectUrlQuery]]):
    original_url = pipeline.handle(RedirectUrlQuery(short_url=short_url))
    return RedirectResponse(url=original_url, status_code=302)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
