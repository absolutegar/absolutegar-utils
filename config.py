import json
from pathlib import Path
from typing import Any, Dict

class ConfigLoader:
    DEFAULTS = {
        "network": "mainnet",
        "timeout": 30,
        "retries": 3,
        "fee_limit": 0.001
    }

    def __init__(self, config_path: str = "config.json"):
        self.path = Path(config_path)
        self.config = self.DEFAULTS.copy()
        self._load()

    def _load(self) -> None:
        if self.path.exists():
            try:
                with open(self.path, "r") as f:
                    user_config = json.load(f)
                    self.config.update(user_config)
            except (json.JSONDecodeError, IOError):
                pass

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self.config[key]