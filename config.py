import json
import os
from typing import Any, Dict, Optional

DEFAULT_CONFIG: Dict[str, Any] = {
    "rpc_url": "https://rpc.ankr.com/eth",
    "chain_id": 1,
    "timeout": 30,
    "max_retries": 3,
    "gas_limit_multiplier": 1.15,
    "slippage_tolerance": 0.5,
}


class ConfigLoader:
    def __init__(self, config_path: Optional[str] = None) -> None:
        self.config_path = config_path
        self._config: Dict[str, Any] = DEFAULT_CONFIG.copy()
        self.load()

    def load(self) -> Dict[str, Any]:
        if self.config_path and os.path.exists(self.config_path):
            with open(self.config_path, "r", encoding="utf-8") as f:
                file_config = json.load(f)
                self._config.update(file_config)

        for key, default_val in DEFAULT_CONFIG.items():
            env_key = f"CRYPTO_{key.upper()}"
            if env_key in os.environ:
                raw_val = os.environ[env_key]
                if isinstance(default_val, int):
                    self._config[key] = int(raw_val)
                elif isinstance(default_val, float):
                    self._config[key] = float(raw_val)
                else:
                    self._config[key] = raw_val

        return self._config

    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)

    @property
    def config(self) -> Dict[str, Any]:
        return self._config.copy()
