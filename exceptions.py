class AbsolutegarError(Exception):
    """Base exception for absolutegar-utils."""

class CryptoProviderError(AbsolutegarError):
    """Raised when external crypto providers fail."""

class ValidationError(AbsolutegarError):
    """Raised when inputs fail validation constraints."""

class TransactionTimeoutError(AbsolutegarError):
    """Raised when transaction mining exceeds thresholds."""

class RateLimitError(AbsolutegarError):
    """Raised when API rate limits are exceeded."""

class InsufficientFundsError(AbsolutegarError):
    """Raised when wallet balance is insufficient."""

ERROR_MAP = {
    429: RateLimitError,
    402: InsufficientFundsError,
    500: CryptoProviderError,
    400: ValidationError
}

def handle_api_status(status_code: int, message: str = ""):
    exception_class = ERROR_MAP.get(status_code, AbsolutegarError)
    raise exception_class(message or f"Request failed with status {status_code}")