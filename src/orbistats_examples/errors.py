class ConfigurationError(ValueError):
    """Raised when required client configuration is missing or invalid."""


class ApiRequestError(RuntimeError):
    """Raised for non-successful HTTP responses."""

    def __init__(self, status_code: int, message: str = "API request failed"):
        self.status_code = status_code
        super().__init__(f"{message} (HTTP {status_code})")


class InvalidResponseError(RuntimeError):
    """Raised when a successful response is not valid JSON or not an object."""
