import logging
import sys
from typing import Optional

class CryptoLogger:
    def __init__(self, name: str, level: int = logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        if not self.logger.handlers:
            self.logger.addHandler(handler)

    def log_error(self, operation: str, error: Exception) -> None:
        error_type = type(error).__name__
        self.logger.error(f'Operation {operation} failed: {error_type} - {str(error)}')

    def safe_execute(self, func, *args, **kwargs) -> Optional[any]:
        try:
            return func(*args, **kwargs)
        except ConnectionError as e:
            self.log_error('network_request', e)
        except ValueError as e:
            self.log_error('data_validation', e)
        except Exception as e:
            self.log_error('unexpected_runtime', e)
        return None