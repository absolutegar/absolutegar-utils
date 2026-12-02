import asyncio
import functools
import logging
from typing import Any, Callable, Tuple, Type, Union

logger = logging.getLogger(__name__)


def retry_network_op(
    max_retries: int = 3,
    initial_delay: float = 1.0,
    backoff_factor: float = 2.0,
    allowed_exceptions: Union[Type[Exception], Tuple[Type[Exception], ...]] = Exception,
) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> Any:
            delay = initial_delay
            for attempt in range(1, max_retries + 1):
                try:
                    return await func(*args, **kwargs)
                except allowed_exceptions as exc:
                    if attempt == max_retries:
                        logger.error("Final retry attempt failed: %s", exc)
                        raise
                    logger.warning(
                        "Attempt %d/%d failed: %s. Retrying in %.2fs",
                        attempt,
                        max_retries,
                        exc,
                        delay,
                    )
                    await asyncio.sleep(delay)
                    delay *= backoff_factor

        return wrapper

    return decorator


class CoreClient:
    def __init__(self, retries: int = 3, delay: float = 1.0) -> None:
        self.retries = retries
        self.delay = delay

    async def call_with_retry(self, func: Callable, *args: Any, **kwargs: Any) -> Any:
        @retry_network_op(max_retries=self.retries, initial_delay=self.delay)
        async def _execute():
            return await func(*args, **kwargs)

        return await _execute()
