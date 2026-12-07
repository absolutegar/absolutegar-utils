import hashlib
import secrets
from typing import Union

def generate_nonce(length: int = 32) -> str:
    return secrets.token_hex(length)

def sha256_hash(data: str) -> str:
    return hashlib.sha256(data.encode('utf-8')).hexdigest()

def format_wei(value: Union[int, float]) -> str:
    return f"{value / 10**18:.18f}"

def validate_address(address: str) -> bool:
    if not address.startswith('0x') or len(address) != 42:
        return False
    return all(c in '0123456789abcdefABCDEF' for c in address[2:])

def batch_process(items: list, chunk_size: int = 100):
    for i in range(0, len(items), chunk_size):
        yield items[i:i + chunk_size]