from pydantic.dataclasses import dataclass
from pydantic import Field

from sqlmodel import Session

from core.domain.exceptions import NotFoundError
from shortener.infrastructure.models.shortened_url_model import ShortenedUrlModel


@dataclass
class RedirectUrlQuery:
    short_url: str = Field(min_length=1, description="The short URL code")


class RedirectUrlQueryHandler:
    def __init__(self, session: Session) -> None:
        self._session = session

    def handle(self, query: RedirectUrlQuery) -> str:
        url = self._session.get(ShortenedUrlModel, query.short_url)
        if not url:
            raise NotFoundError("ShortenedUrl", query.short_url)
        return url.original_url