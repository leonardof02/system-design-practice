from shortener.domain.shorted_url import ShortedUrl
from datetime import datetime
from sqlmodel import SQLModel, Field


class ShortenedUrlModel(SQLModel, table=True):
    original_url: str = Field(index=True)
    short_url: str = Field(primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)

    @classmethod
    def from_domain(cls, domain: ShortedUrl) -> "ShortenedUrlModel":
        return cls(
            original_url=domain.original_url,
            short_url=domain.short_url,
            created_at=domain.created_at,
        )

    def to_domain(self) -> ShortedUrl:
        return ShortedUrl(
            original_url=self.original_url,
            short_url=self.short_url,
            created_at=self.created_at,
        )
