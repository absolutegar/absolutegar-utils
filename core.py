from decimal import Decimal, ROUND_DOWN
from typing import Union


def to_satoshi(amount: Union[float, str, Decimal]) -> int:
    dec_amount = Decimal(str(amount))
    return int(dec_amount * Decimal("100000000"))


def from_satoshi(sats: int) -> Decimal:
    return Decimal(sats) / Decimal("100000000")


def format_crypto_amount(amount: Union[float, str, Decimal], decimals: int = 8) -> str:
    fmt = Decimal(str(amount)).quantize(Decimal(10) ** -decimals, rounding=ROUND_DOWN)
    formatted = f"{fmt:f}"
    return formatted.rstrip("0").rstrip(".") if "." in formatted else formatted


def calculate_slippage(expected_price: float, actual_price: float) -> float:
    if expected_price <= 0:
        raise ValueError("Expected price must be positive")
    return abs(actual_price - expected_price) / expected_price * 100.0


def normalize_hex_prefix(val: str) -> str:
    cleaned = val.strip().lower()
    return cleaned if cleaned.startswith("0x") else f"0x{cleaned}"
