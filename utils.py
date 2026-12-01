import hashlib
import hmac
from typing import Dict, Optional

def generate_signature(api_secret: str, payload: str) -> str:
    """Generates a HMAC-SHA256 signature for API requests."""
    return hmac.new(
        api_secret.encode('utf-8'),
        payload.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def format_order_params(symbol: str, price: float, quantity: float) -> Dict[str, str]:
    """Normalizes trade parameters for exchange compatibility."""
    return {
        "symbol": symbol.upper(),
        "price": f"{price:.8f}",
        "quantity": f"{quantity:.8f}"
    }

def validate_api_key(key: Optional[str]) -> bool:
    """Validates API key existence and basic format constraints."""
    if not key or len(key) < 32:
        return False
    return True

def calculate_fee(amount: float, rate: float = 0.001) -> float:
    """Calculates platform transaction fees based on amount."""
    return round(amount * rate, 8)