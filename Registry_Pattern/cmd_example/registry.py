from functools import wraps
from typing import Callable, Any

_registry: list[tuple[str, str, Callable[..., None]]] = []

def register_command(group: str, name: str):
    def decorator(func: Callable[..., None]):
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any):
            return func(*args, **kwargs)
        _registry.append((group,name,wrapper))
        return wrapper
    return decorator

def get_registry():
    return _registry.copy()