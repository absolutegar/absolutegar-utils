from typing import Dict, Any, Final
from dataclasses import dataclass

@dataclass(frozen=True)
class CryptoConfig:
    network: str
    timeout: int
    retries: int

def get_default_config() -> CryptoConfig:
    """Returns default configuration for absolute-gar crypto operations."""
    return CryptoConfig(network="mainnet", timeout=30, retries=3)

def validate_config(config: CryptoConfig) -> bool:
    """Validates network settings and connection parameters."""
    return all([
        config.network in ["mainnet", "testnet"],
        config.timeout > 0,
        config.retries >= 0
    ])

API_ENDPOINTS: Final[Dict[str, str]] = {
    "mainnet": "https://api.absolutegar.io/v1",
    "testnet": "https://testnet.absolutegar.io/v1"
}