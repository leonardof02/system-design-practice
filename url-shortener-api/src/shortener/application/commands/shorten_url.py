from pydantic import BaseModel, field_validator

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


class ShortenUrlCommandHandler:
    def __init__(self, url_repository: UrlRepository, hash_generator: HashGenerator):
        self.url_repository = url_repository
        self.hash_generator = hash_generator

    def handle(self, command: ShortenUrlCommand) -> ShortedUrl:
        short_url = self.hash_generator.generate(command.url)
        shorted_url = ShortedUrl.create(command.url, short_url)
        self.url_repository.register_url(shorted_url)
        return shorted_url
