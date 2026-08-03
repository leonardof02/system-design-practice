from abc import ABC, abstractmethod
from shortener.domain.shorted_url import ShortedUrl


class UrlRepository(ABC):
    @abstractmethod
    def register_url(self, url: ShortedUrl) -> None:
        pass

    @abstractmethod
    def find_by_short_url(self, short_url: str) -> ShortedUrl | None:
        pass
