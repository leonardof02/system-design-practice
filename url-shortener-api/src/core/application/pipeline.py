from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Any, Generic, TypeVar

T = TypeVar("T")


class PipelineBehavior(ABC):
    @abstractmethod
    def handle(self, request: Any, next_: Callable[[Any], Any]) -> Any:
        pass


class Pipeline(Generic[T]):
    def __init__(self, handler: Callable[[T], Any], behaviors: list[PipelineBehavior]) -> None:
        self._handler = handler
        self._behaviors = behaviors

    def handle(self, request: T) -> Any:
        def run(index: int, req: T) -> Any:
            if index < len(self._behaviors):
                return self._behaviors[index].handle(req, lambda r: run(index + 1, r))
            return self._handler(req)
        return run(0, request)
