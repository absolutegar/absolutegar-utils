import hashlib
import hmac
import json
from typing import Any, Dict

def generate_signature(api_secret: str, payload: Dict[str, Any]) -> str:
    message = json.dumps(payload, sort_keys=True, separators=(',', ':'))
    return hmac.new(
        api_secret.encode('utf-8'),
        message.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def validate_order_data(data: Dict[str, Any]) -> bool:
    required_fields = {'symbol', 'side', 'type', 'quantity'}
    return required_fields.issubset(data.keys())

def format_price(amount: float, precision: int = 8) -> str:
    return f"{amount:.{precision}f}".rstrip('0').rstrip('.')

def parse_crypto_response(response_text: str) -> Dict[str, Any]:
    try:
        data = json.loads(response_text)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}