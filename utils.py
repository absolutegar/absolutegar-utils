import hashlib
import hmac
from typing import Optional


class CryptoUtils:
    @staticmethod
    def generate_signature(secret: str, message: str) -> str:
        return hmac.new(
            secret.encode(),
            message.encode(),
            hashlib.sha256
        ).hexdigest()

    @staticmethod
    def validate_address(address: str, prefix: str = '0x') -> bool:
        if not address.startswith(prefix):
            return False
        return len(address) == 42 and all(c in '0123456789abcdefABCDEF' for c in address[2:])

    @staticmethod
    def format_wei_to_eth(wei: int) -> float:
        return float(wei) / 10**18


def sanitize_input(data: str) -> str:
    return data.strip().lower()


def get_checksum(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()