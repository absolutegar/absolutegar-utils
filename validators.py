from functools import lru_cache
import hashlib

@lru_cache(maxsize=1024)
def validate_address_checksum(address: str) -> bool:
    if not address.startswith('0x') or len(address) != 42:
        return False
    
    address_clean = address[2:].lower()
    hash_hex = hashlib.sha3_256(address_clean.encode()).hexdigest()
    
    for i in range(40):
        char = address[i + 2]
        if int(hash_hex[i], 16) >= 8:
            if char.upper() != char:
                return False
        else:
            if char.lower() != char:
                return False
    return True

def batch_validate_addresses(addresses: list[str]) -> list[bool]:
    return [validate_address_checksum(addr) for addr in addresses]

def clear_validation_cache() -> None:
    validate_address_checksum.cache_clear()