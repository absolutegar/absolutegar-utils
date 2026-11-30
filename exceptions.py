class CryptoError(Exception):
    """Base exception for absolutegar-utils."""


class DataFormatError(CryptoError):
    """Raised when input data schema is invalid."""


class ConnectionTimeoutError(CryptoError):
    """Raised when exchange API request expires."""


class ValidationError(CryptoError):
    """Raised when cryptographic signature validation fails."""


def handle_crypto_exception(exc: Exception) -> None:
    """Standardized exception propagation for crypto operations."""
    if isinstance(exc, CryptoError):
        raise exc
    raise CryptoError(f"Unhandled system error: {str(exc)}") from exc