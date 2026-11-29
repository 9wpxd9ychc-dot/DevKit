"""Reusable input validation primitives."""
from __future__ import annotations
import re
from typing import Any
_EMAIL = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

def require_non_empty(value: str, *, field: str = "value") -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    return value.strip()

def is_email(value: str) -> bool:
    return bool(_EMAIL.fullmatch(value.strip()))

def require_type(value: Any, expected: type, *, field: str = "value") -> Any:
    if not isinstance(value, expected):
        raise TypeError(f"{field} must be {expected.__name__}")
    return value
