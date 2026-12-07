import functools
import logging
import random
import time
from typing import Any, Callable, Tuple, Type

logger = logging.getLogger(__name__)


def retry_on_failure(
    retries: int = 3,
    backoff_factor: float = 0.5,
    exceptions: Tuple[Type[BaseException], ...] = (ConnectionError, TimeoutError),
) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            attempt = 0
            delay = backoff_factor
            while True:
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    attempt += 1
                    if attempt >= retries:
                        logger.error("Max retries exceeded for %s: %s", func.__name__, exc)
                        raise
                    jitter = random.uniform(0.05, 0.25)
                    sleep_time = delay + jitter
                    logger.warning("Retry %d/%d for %s after error: %s", attempt, retries, func.__name__, exc)
                    time.sleep(sleep_time)
                    delay *= 2
        return wrapper
    return decorator


class RPCProcessor:
    def __init__(self, retries: int = 3, backoff: float = 0.5):
        self.retries = retries
        self.backoff = backoff

    def process(self, payload: dict, send_func: Callable[[dict], Any]) -> Any:
        @retry_on_failure(retries=self.retries, backoff_factor=self.backoff)
        def _send() -> Any:
            return send_func(payload)

        return _send()
