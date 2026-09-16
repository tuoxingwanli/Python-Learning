from collections.abc import Callable
from functools import wraps
from typing import Any

def trace(events: list[str]) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def decorator(function: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(function)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            events.append(f"enter:{function.__name__}")
            try:
                return function(*args, **kwargs)
            finally:
                events.append(f"exit:{function.__name__}")

        return wrapper
    
    return decorator

events: list[str] = []

@trace(events)
def add(left: int, right: int) -> int:
    """相加。"""
    return left + right

assert add(2, 3) == 5
assert add.__name__ == "add"
assert add.__doc__ == "相加。"
assert events == ["enter:add", "exit:add"]