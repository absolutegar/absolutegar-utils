import hashlib
import hmac
from decimal import Decimal
from typing import Any, Dict

def format_amount(value: float, precision: int = 8) -> Decimal:
    return Decimal(str(value)).quantize(Decimal(f'1.{"0" * precision}'))

def generate_signature(api_secret: str, payload: str) -> str:
    return hmac.new(
        api_secret.encode('utf-8'),
        payload.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def sanitize_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    return {k: v for k, v in data.items() if v is not None}

def to_wei(amount: float) -> int:
    return int(amount * 10**18)

def from_wei(amount: int) -> Decimal:
    return Decimal(amount) / Decimal(10**18)