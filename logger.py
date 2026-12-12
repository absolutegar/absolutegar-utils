import logging
import sys
from typing import Optional

def get_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """Configure and return a standard crypto logger."""
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

class CryptoLogger:
    """Utility wrapper for module-specific logging."""
    def __init__(self, name: str) -> None:
        self.logger = get_logger(name)

    def log_trade(self, symbol: str, amount: float, price: float) -> None:
        """Log execution of trade actions."""
        self.logger.info(f"Trade executed: {symbol} | {amount} @ {price}")

    def log_error(self, message: str, exc: Optional[Exception] = None) -> None:
        """Log error events with optional exception details."""
        if exc:
            self.logger.error(f"{message}: {str(exc)}", exc_info=True)
        else:
            self.logger.error(message)