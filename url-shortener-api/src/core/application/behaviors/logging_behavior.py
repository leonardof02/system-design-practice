import json
import logging
import time
import uuid
from collections.abc import Callable
from contextvars import ContextVar
from typing import Any

from core.application.pipeline import PipelineBehavior

request_id_var: ContextVar[str] = ContextVar("request_id")

logger = logging.getLogger("url_shortener.behaviors")


def sanitize(value: Any) -> str:
    text = str(value)
    if len(text) > 200:
        return text[:197] + "..."
    return text


class LoggingBehavior(PipelineBehavior):
    def handle(self, request: Any, next_: Callable[[Any], Any]) -> Any:
        request_type = type(request).__name__
        request_id = request_id_var.get(uuid.uuid4().hex[:8])
        start = time.perf_counter()

        logger.info(
            json.dumps(
                {
                    "event": "handle.start",
                    "request_id": request_id,
                    "request_type": request_type,
                    "payload": sanitize(request),
                }
            )
        )

        try:
            result = next_(request)
            elapsed = (time.perf_counter() - start) * 1000

            logger.info(
                json.dumps(
                    {
                        "event": "handle.success",
                        "request_id": request_id,
                        "request_type": request_type,
                        "elapsed_ms": round(elapsed, 2),
                        "result": sanitize(result),
                    }
                )
            )
            return result
        except Exception as e:
            elapsed = (time.perf_counter() - start) * 1000

            logger.error(
                json.dumps(
                    {
                        "event": "handle.error",
                        "request_id": request_id,
                        "request_type": request_type,
                        "elapsed_ms": round(elapsed, 2),
                        "error": type(e).__name__,
                        "detail": str(e),
                    }
                )
            )
            raise
