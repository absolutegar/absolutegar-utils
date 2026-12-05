import hashlib
import hmac
from functools import lru_cache
from typing import Final

CACHE_SIZE: Final[int] = 1024

class CryptoProcessor:
    def __init__(self, secret: bytes) -> None:
        self._secret = secret

    @lru_cache(maxsize=CACHE_SIZE)
    def compute_hmac(self, message: bytes) -> bytes:
        return hmac.new(
            self._secret,
            msg=message,
            digestmod=hashlib.sha256
        ).digest()

    def batch_process(self, messages: list[bytes]) -> list[bytes]:
        return [self.compute_hmac(m) for m in messages]

    def clear_cache(self) -> None:
        self.compute_hmac.cache_clear()

class HashBuffer:
    __slots__ = ('buffer', 'size')

    def __init__(self, size: int = 4096) -> None:
        self.buffer = bytearray(size)
        self.size = size

    def update(self, data: bytes) -> None:
        if len(data) > self.size:
            raise ValueError('data exceeds buffer capacity')
        self.buffer[:len(data)] = data

    def get_hash(self) -> str:
        return hashlib.sha256(self.buffer).hexdigest()