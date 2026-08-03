from datetime import datetime

from pydantic import BaseModel, field_validator

from core.domain.exceptions import ConflictError
from shortener.domain.shorted_url import ShortedUrl
from shortener.domain.abstractions.hash_generator import HashGenerator
from shortener.domain.abstractions.url_repository import UrlRepository


class ShortenUrlCommand(BaseModel):
    url: str

    @field_validator("url")
    @classmethod
    def url_must_be_valid(cls, v: str) -> str:
        if not v:
            raise ValueError("URL must not be empty")
        if not v.startswith(("http://", "https://")):
            raise ValueError("URL must start with http:// or https://")
        return v


class ShortenUrlResponse(BaseModel):
    original_url: str
    short_url: str
    created_at: datetime


class ShortenUrlCommandHandler:
    def __init__(
        self,
        url_repository: UrlRepository,
        hash_generator: HashGenerator,
        max_collision_attempts: int = 3,
    ):
        self.url_repository = url_repository
        self.hash_generator = hash_generator
        self.max_collision_attempts = max_collision_attempts

    def handle(self, command: ShortenUrlCommand) -> ShortenUrlResponse:
        for _ in range(self.max_collision_attempts):
            short_url = self.hash_generator.generate(command.url)
            shorted_url = ShortedUrl.create(command.url, short_url)
            try:
                self.url_repository.register_url(shorted_url)
            except ConflictError:
                continue
            return ShortenUrlResponse(
                original_url=shorted_url.original_url,
                short_url=shorted_url.short_url,
                created_at=shorted_url.created_at,
            )
        raise ConflictError("Could not generate a unique short URL, try again")
