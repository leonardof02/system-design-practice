from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from core.domain.exceptions import ConflictError
from shortener.domain.abstractions.url_repository import UrlRepository
from shortener.domain.shorted_url import ShortedUrl
from shortener.infrastructure.models.shortened_url_model import ShortenedUrlModel


class PostgreSqlUrlRepository(UrlRepository):
    def __init__(self, session: Session):
        self.session = session

    def register_url(self, url: ShortedUrl) -> None:
        model = ShortenedUrlModel.from_domain(url)
        self.session.add(model)
        try:
            self.session.commit()
        except IntegrityError:
            self.session.rollback()
            raise ConflictError(f"short URL already exists: {url.short_url}")

    def find_by_short_url(self, short_url: str) -> ShortedUrl | None:
        model = self.session.get(ShortenedUrlModel, short_url)
        return model.to_domain() if model else None
