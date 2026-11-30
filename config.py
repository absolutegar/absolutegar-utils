import json
import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, path: str, defaults: Dict[str, Any] = None):
        self.path = path
        self.defaults = defaults or {}
        self._config = self._load()

    def _load(self) -> Dict[str, Any]:
        if not os.path.exists(self.path):
            return self.defaults
        with open(self.path, 'r') as f:
            try:
                data = json.load(f)
                return {**self.defaults, **data}
            except json.JSONDecodeError:
                return self.defaults

    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self._config[key]

    def __repr__(self) -> str:
        return f"ConfigLoader(path={self.path!r})"