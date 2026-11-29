class AbsolutegarError(Exception):
    """Base exception for the absolutegar-utils library."""

class CryptoOperationError(AbsolutegarError):
    """Raised when cryptographic operations fail."""

class ConfigurationError(AbsolutegarError):
    """Raised when environment or settings are invalid."""

class NetworkTimeoutError(AbsolutegarError):
    """Raised when remote calls exceed threshold."""

class ValidationError(AbsolutegarError):
    """Raised when input validation fails."""

class SignatureMismatchError(CryptoOperationError):
    """Raised when verification of signatures fails."""

class KeyFormatError(CryptoOperationError):
    """Raised when key parsing fails."""