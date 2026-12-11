from typing import Any, Optional

class CryptoValidationError(Exception):
    pass

def validate_address(address: Any) -> str:
    if not isinstance(address, str):
        raise CryptoValidationError("address must be a string")
    if len(address) < 26 or len(address) > 35:
        raise CryptoValidationError("invalid address length")
    if not address.isalnum():
        raise CryptoValidationError("address contains illegal characters")
    return address

def validate_amount(amount: Any) -> float:
    try:
        val = float(amount)
    except (ValueError, TypeError):
        raise CryptoValidationError("amount must be a numeric value")
    if val <= 0:
        raise CryptoValidationError("amount must be positive")
    return val

def safe_get_asset(data: dict, key: str) -> Optional[str]:
    try:
        return str(data[key])
    except (KeyError, TypeError):
        return None