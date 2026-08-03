class ValidationError(Exception):
    def __init__(self, errors: list[dict]) -> None:
        self.errors = errors
        detail = "; ".join(e.get("detail") or e.get("message", "") for e in errors)
        super().__init__(detail)
