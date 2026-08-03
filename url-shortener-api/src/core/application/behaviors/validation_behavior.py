from collections.abc import Callable
from typing import Any

from pydantic import TypeAdapter, ValidationError as PydanticValidationError

from core.application.pipeline import PipelineBehavior
from core.application.validation import ValidationError


class ValidationBehavior(PipelineBehavior):
    def __init__(self, model: type) -> None:
        self._adapter = TypeAdapter(model)

    def handle(self, request: Any, next_: Callable[[Any], Any]) -> Any:
        try:
            validated = self._adapter.validate_python(request)
        except PydanticValidationError as e:
            raise ValidationError(
                [
                    {
                        "field": ".".join(str(l) for l in err["loc"]),
                        "detail": err["msg"],
                        "code": err.get("type", "invalid"),
                    }
                    for err in e.errors()
                ]
            ) from e
        return next_(validated)
