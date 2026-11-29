"""Retry helpers for transient failures."""
from __future__ import annotations
import asyncio
import random
import time
from collections.abc import Callable
from functools import wraps
from typing import Any, TypeVar
F = TypeVar("F", bound=Callable[..., Any])

def retry(*, attempts: int = 3, delay: float = 0.25, backoff: float = 2.0, exceptions: tuple[type[Exception], ...] = (Exception,), jitter: float = 0.0) -> Callable[[F], F]:
    if attempts < 1 or delay < 0 or backoff < 1 or jitter < 0:
        raise ValueError("Invalid retry configuration")
    def decorate(func: F) -> F:
        @wraps(func)
        def wrapped(*args: Any, **kwargs: Any) -> Any:
            wait = delay
            for index in range(attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if index == attempts - 1:
                        raise
                    time.sleep(wait + random.uniform(0, jitter))
                    wait *= backoff
        return wrapped  # type: ignore[return-value]
    return decorate

async def async_retry(operation: Callable[[], Any], *, attempts: int = 3, delay: float = 0.25, backoff: float = 2.0, exceptions: tuple[type[Exception], ...] = (Exception,)) -> Any:
    if attempts < 1 or delay < 0 or backoff < 1:
        raise ValueError("Invalid retry configuration")
    wait = delay
    for index in range(attempts):
        try:
            result = operation()
            return await result if hasattr(result, "__await__") else result
        except exceptions:
            if index == attempts - 1:
                raise
            await asyncio.sleep(wait)
            wait *= backoff
