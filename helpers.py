import hashlib
import hmac
from decimal import Decimal
from typing import Any, Dict

def generate_signature(api_secret: str, message: str) -> str:
    return hmac.new(
        api_secret.encode('utf-8'),
        message.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def format_amount(amount: Any, precision: int = 8) -> Decimal:
    return Decimal(str(amount)).quantize(Decimal(f'1.{"0" * precision}'))

def validate_order_payload(payload: Dict[str, Any]) -> bool:
    required = {'symbol', 'side', 'type', 'quantity'}
    return all(key in payload for key in required)

def calculate_fee(amount: Decimal, fee_rate: Decimal) -> Decimal:
    return (amount * fee_rate).quantize(Decimal('1.00000000'))