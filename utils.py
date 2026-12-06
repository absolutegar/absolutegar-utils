import hashlib
import hmac
import time
from typing import Dict, Any

def generate_signature(api_secret: str, message: str) -> str:
    return hmac.new(
        api_secret.encode('utf-8'),
        message.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def format_payload(params: Dict[str, Any]) -> str:
    sorted_keys = sorted(params.keys())
    return '&'.join(f'{k}={params[k]}' for k in sorted_keys)

def get_timestamp() -> int:
    return int(time.time() * 1000)

def validate_order_data(data: Dict[str, Any]) -> bool:
    required_fields = ['symbol', 'side', 'type', 'quantity']
    return all(field in data for field in required_fields)

def sanitize_price(price: float, precision: int = 8) -> float:
    return round(float(price), precision)

def derive_account_id(public_key: str) -> str:
    return hashlib.sha256(public_key.encode('utf-8')).hexdigest()[:16]