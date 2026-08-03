from abc import ABC, abstractmethod


class HashGenerator(ABC):
    @abstractmethod
    def generate(self, text: str, length: int = 7) -> str:
        pass
