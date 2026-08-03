from datetime import datetime


class ShortedUrl:
    _original_url: str
    _short_url: str
    _created_at: datetime

    @staticmethod
    def create(original_url: str, short_url: str) -> "ShortedUrl":
        return ShortedUrl(original_url, short_url, datetime.now())

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def original_url(self) -> str:
        return self._original_url

    @property
    def short_url(self) -> str:
        return self._short_url

    def __init__(
        self, original_url: str, short_url: str, created_at: datetime = datetime.now()
    ):
        self._original_url = original_url
        self._short_url = short_url
        self._created_at = created_at

    def __str__(self):
        return (
            f"ShortedUrl(original_url={self.original_url}, short_url={self.short_url})"
        )

    def __repr__(self):
        return (
            f"ShortedUrl(original_url={self.original_url}, short_url={self.short_url})"
        )
