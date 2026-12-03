import logging
from typing import Any, Optional

class CryptoTransactionError(Exception):
    """Base exception for absolutegar-utils crypto operations."""

class TransactionHandler:
    def __init__(self, logger: Optional[logging.Logger] = None):
        self.logger = logger or logging.getLogger(__name__)

    def execute_transfer(self, amount: float, recipient: str) -> bool:
        try:
            if amount <= 0:
                raise ValueError("Amount must be positive")
            if not recipient:
                raise ValueError("Recipient address required")
            
            return self._process_blockchain_tx(amount, recipient)
        except ValueError as e:
            self.logger.error(f"Validation error: {e}")
            return False
        except ConnectionError as e:
            self.logger.critical(f"Network failure: {e}")
            raise CryptoTransactionError("Node unreachable") from e
        except Exception as e:
            self.logger.exception(f"Unexpected error: {e}")
            return False

    def _process_blockchain_tx(self, amount: float, recipient: str) -> bool:
        # Simulated blockchain interaction
        if amount > 1000000:
            raise ConnectionError("Gateway timeout")
        return True