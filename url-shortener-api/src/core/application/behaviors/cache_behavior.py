import json
import logging
from collections.abc import Callable
from typing import Any

from core.application.cache import RedisCache
from core.application.pipeline import PipelineBehavior

logger = logging.getLogger("url_shortener.behaviors.cache")


class CacheBehavior(PipelineBehavior):
    def __init__(self, cache: RedisCache) -> None:
        self._cache = cache

    def handle(self, request: Any, next_: Callable[[Any], Any]) -> Any:
        request_type = type(request).__name__
        key = self._cache.make_key((request_type, request))

        cached = self._cache.get(key)
        if cached is not None:
            logger.info(json.dumps({"event": "cache.hit", "key": key}))
            return json.loads(cached)

        result = next_(request)
        self._cache.set(key, json.dumps(result, default=str))
        logger.info(json.dumps({"event": "cache.miss", "key": key}))
        return result
