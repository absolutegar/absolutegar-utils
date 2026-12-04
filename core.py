import hashlib
from functools import lru_cache
from typing import List, Union


@lru_cache(maxsize=4096)
def double_sha256(data: bytes) -> bytes:
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()


def fast_merkle_root(hashes: List[Union[bytes, str]]) -> bytes:
    if not hashes:
        raise ValueError("Cannot compute Merkle root of an empty list")

    current_level = [
        bytes.fromhex(h) if isinstance(h, str) else h for h in hashes
    ]

    while len(current_level) > 1:
        if len(current_level) % 2 != 0:
            current_level.append(current_level[-1])

        next_level = []
        for i in range(0, len(current_level), 2):
            combined = current_level[i] + current_level[i + 1]
            next_level.append(double_sha256(combined))

        current_level = next_level

    return current_level[0]


def batch_verify_hashes(
    data_list: List[bytes], target_hashes: List[bytes]
) -> List[bool]:
    if len(data_list) != len(target_hashes):
        raise ValueError("Input lists must have identical lengths")

    return [
        double_sha256(data) == target
        for data, target in zip(data_list, target_hashes)
    ]
