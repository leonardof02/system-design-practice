from shortener.domain.abstractions.url_repository import UrlRepository
from shortener.domain.shorted_url import ShortedUrl
from shortener.infrastructure.models.shortened_url_model import ShortenedUrlModel
from sqlmodel import Session


class PostgreSqlUrlRepository(UrlRepository):
    def __init__(self, session: Session):
        self.session = session

    def register_url(self, url: ShortedUrl) -> None:
        model = ShortenedUrlModel.from_domain(url)
        self.session.add(model)
        self.session.commit()
