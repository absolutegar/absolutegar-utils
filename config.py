import os
from typing import Dict, Any
from dataclasses import dataclass

@dataclass(frozen=True)
class CryptoConfig:
    network: str = "mainnet"
    timeout: int = 30
    batch_size: int = 100

def load_config() -> Dict[str, Any]:
    return {
        "rpc_url": os.getenv("RPC_URL", "https://api.absolutegar.io"),
        "api_key": os.getenv("API_KEY"),
        "settings": CryptoConfig(),
        "debug": os.getenv("DEBUG", "false").lower() == "true"
    }

def validate_env(config: Dict[str, Any]) -> bool:
    required = ["rpc_url", "api_key"]
    return all(config.get(key) for key in required)