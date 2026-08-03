from typing import Any

import redis


class RedisCache:
    def __init__(self, client: redis.Redis, default_ttl: int = 300) -> None:
        self._client = client
        self._default_ttl = default_ttl

    def make_key(self, parts: tuple[Any, ...]) -> str:
        return "url_shortener:cache:" + ":".join(str(p) for p in parts)

    def get(self, key: str) -> Any | None:
        value = self._client.get(key)
        if value is not None:
            return value
        return None

    def set(self, key: str, value: Any, ttl: int | None = None) -> None:
        ttl = ttl if ttl is not None else self._default_ttl
        self._client.setex(key, ttl, value)

    def invalidate_by_prefix(self, prefix: str) -> int:
        cursor = 0
        deleted = 0
        pattern = f"url_shortener:cache:{prefix}:*"
        while True:
            cursor, keys = self._client.scan(cursor, match=pattern, count=100)
            if keys:
                deleted += self._client.delete(*keys)
            if cursor == 0:
                break
        return deleted
