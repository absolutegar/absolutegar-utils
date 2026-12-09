import logging
import sys
from typing import Optional

def get_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """Initialize and return a configured logger instance."""
    logger: logging.Logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler: logging.StreamHandler = logging.StreamHandler(sys.stdout)
        formatter: logging.Formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

class CryptoLogger:
    """Custom logger wrapper for crypto operations."""
    def __init__(self, name: str, level: int = logging.INFO) -> None:
        self.logger: logging.Logger = get_logger(name, level)

    def log_trade(self, message: str, level: int = logging.INFO) -> None:
        """Log trading activities with specific formatting."""
        self.logger.log(level, f"[TRADE] {message}")

    def log_error(self, error: Exception, context: Optional[str] = None) -> None:
        """Log exceptions with optional diagnostic context."""
        msg: str = f"[ERROR] {context}: {str(error)}" if context else f"[ERROR] {str(error)}"
        self.logger.error(msg)