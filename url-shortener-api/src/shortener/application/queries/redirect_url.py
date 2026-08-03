from pydantic.dataclasses import dataclass
from pydantic import Field

from core.domain.exceptions import NotFoundError
from shortener.domain.abstractions.url_repository import UrlRepository


@dataclass
class RedirectUrlQuery:
    short_url: str = Field(min_length=1, description="The short URL code")


class RedirectUrlQueryHandler:
    def __init__(self, url_repository: UrlRepository) -> None:
        self._url_repository = url_repository

    def handle(self, query: RedirectUrlQuery) -> str:
        url = self._url_repository.find_by_short_url(query.short_url)
        if not url:
            raise NotFoundError("ShortenedUrl", query.short_url)
        return url.original_url
