import hashlib
import hmac
import time
from decimal import Decimal
from typing import Dict, Union

UNITS = {
    "wei": Decimal("1"),
    "gwei": Decimal("1000000000"),
    "ether": Decimal("1000000000000000000"),
}


def to_wei(amount: Union[int, float, str], unit: str = "ether") -> int:
    unit_value = UNITS.get(unit.lower())
    if not unit_value:
        raise ValueError(f"Unknown unit: {unit}")
    return int(Decimal(str(amount)) * unit_value)


def from_wei(amount: int, unit: str = "ether") -> Decimal:
    unit_value = UNITS.get(unit.lower())
    if not unit_value:
        raise ValueError(f"Unknown unit: {unit}")
    return Decimal(amount) / unit_value


def to_satoshi(btc_amount: Union[float, str, Decimal]) -> int:
    return int(Decimal(str(btc_amount)) * Decimal("100000000"))


def generate_signature(secret: str, message: str) -> str:
    return hmac.new(
        secret.encode("utf-8"),
        message.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()


def calculate_slippage(expected_price: float, actual_price: float) -> float:
    if expected_price <= 0:
        raise ValueError("Expected price must be positive")
    return ((actual_price - expected_price) / expected_price) * 100.0


def build_auth_headers(api_key: str, secret: str, payload: str = "") -> Dict[str, str]:
    timestamp = str(int(time.time() * 1000))
    message = f"{timestamp}{payload}"
    signature = generate_signature(secret, message)
    return {
        "X-API-KEY": api_key,
        "X-SIGNATURE": signature,
        "X-TIMESTAMP": timestamp,
    }
