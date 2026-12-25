from __future__ import annotations
import time
from typing import Callable, TypeVar

T = TypeVar("T")

def with_retry(fn: Callable[[], T], attempts: int = 3, delay_s: float = 0.5) -> T:
    last_error: Exception | None = None
    for i in range(attempts):
        try:
            return fn()
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            if i < attempts - 1:
                time.sleep(delay_s * (i + 1))
    assert last_error is not None
    raise last_error
