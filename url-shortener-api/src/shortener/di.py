from collections.abc import Iterable

import redis
from dishka import Provider, Scope, provide
from sqlmodel import Session

from core.application.behaviors.cache_behavior import CacheBehavior
from core.application.behaviors.logging_behavior import LoggingBehavior
from core.application.behaviors.validation_behavior import ValidationBehavior
from core.application.cache import RedisCache
from core.application.pipeline import Pipeline
from core.settings import Settings

from shortener.application.commands.shorten_url import (
    ShortenUrlCommand,
    ShortenUrlCommandHandler,
)

from shortener.application.queries.redirect_url import (
    RedirectUrlQuery,
    RedirectUrlQueryHandler,
)

from shortener.domain.abstractions.hash_generator import HashGenerator
from shortener.domain.abstractions.url_repository import UrlRepository
from shortener.infrastructure.base62_hash_generator import Base62HashGenerator
from shortener.infrastructure.database_connection import DatabaseConnection

from shortener.infrastructure.repositories.postgresql_url_repository import (
    PostgreSqlUrlRepository,
)


class DatabaseProvider(Provider):
    @provide(scope=Scope.APP)
    def db_connection(self, settings: Settings) -> DatabaseConnection:
        return DatabaseConnection(settings)

    @provide(scope=Scope.REQUEST)
    def session(self, db: DatabaseConnection) -> Iterable[Session]:
        with Session(db.engine) as session:
            yield session


class UrlRepositoryProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def url_repository(self, session: Session) -> UrlRepository:
        return PostgreSqlUrlRepository(session)


class HashGeneratorProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def hash_generator(self) -> HashGenerator:
        return Base62HashGenerator()


class RedisCacheProvider(Provider):
    @provide(scope=Scope.APP)
    def redis_client(self, settings: Settings) -> redis.Redis:
        return redis.Redis.from_url(settings.redis_url, decode_responses=True)

    @provide(scope=Scope.APP)
    def cache(self, client: redis.Redis, settings: Settings) -> RedisCache:
        return RedisCache(client, default_ttl=settings.redis_cache_ttl)


class ShortenUrlCommandHandlerProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def shorten_url_pipeline(
        self,
        url_repository: UrlRepository,
        hash_generator: HashGenerator,
        settings: Settings,
    ) -> Pipeline[ShortenUrlCommand]:
        handler = ShortenUrlCommandHandler(
            url_repository,
            hash_generator,
            max_collision_attempts=settings.shortener_collision_attempts,
        )
        return Pipeline(
            handler.handle,
            [
                LoggingBehavior(),
                ValidationBehavior(ShortenUrlCommand),
            ],
        )


class RedirectUrlQueryHandlerProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def redirect_url_query_handler(
        self, url_repository: UrlRepository, cache: RedisCache
    ) -> Pipeline[RedirectUrlQuery]:
        handler = RedirectUrlQueryHandler(url_repository)
        return Pipeline(
            handler.handle,
            [
                LoggingBehavior(),
                ValidationBehavior(RedirectUrlQuery),
                CacheBehavior(cache),
            ],
        )