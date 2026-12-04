class AbsolutegarError(Exception):
    """Base exception for absolutegar-utils."""

class ChainError(AbsolutegarError):
    """Raised for blockchain network issues."""

class ValidationError(AbsolutegarError):
    """Raised for invalid data formats."""

class RateLimitError(AbsolutegarError):
    """Raised when API thresholds are exceeded."""

class SignatureError(AbsolutegarError):
    """Raised for cryptographic signing failures."""

class KeyManagementError(AbsolutegarError):
    """Raised for wallet or key storage issues."""