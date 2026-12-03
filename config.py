import json
from pathlib import Path
from typing import Any, Dict

DEFAULT_CONFIG = {
    "rpc_url": "https://mainnet.infura.io/v3/",
    "timeout": 30,
    "retries": 3,
    "log_level": "INFO"
}

class ConfigLoader:
    def __init__(self, path: str = "config.json"):
        self.path = Path(path)

    def load(self) -> Dict[str, Any]:
        config = DEFAULT_CONFIG.copy()
        if self.path.exists():
            try:
                with open(self.path, "r") as f:
                    config.update(json.load(f))
            except (json.JSONDecodeError, IOError):
                pass
        return config

    @staticmethod
    def save(data: Dict[str, Any], path: str = "config.json") -> None:
        with open(path, "w") as f:
            json.dump(data, f, indent=4)