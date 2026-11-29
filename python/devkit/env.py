"""Environment-variable parsing without implicit .env loading."""
from __future__ import annotations
import os
from collections.abc import Mapping

def get_env(name: str, default: str | None = None, *, environ: Mapping[str, str] | None = None) -> str | None:
    return (os.environ if environ is None else environ).get(name, default)

def get_bool(name: str, default: bool = False, *, environ: Mapping[str, str] | None = None) -> bool:
    raw = get_env(name, None, environ=environ)
    if raw is None:
        return default
    normalized = raw.strip().lower()
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"Environment variable {name!r} is not a valid boolean")

def get_int(name: str, default: int, *, minimum: int | None = None, maximum: int | None = None, environ: Mapping[str, str] | None = None) -> int:
    raw = get_env(name, None, environ=environ)
    value = default if raw is None else int(raw)
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be >= {minimum}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{name} must be <= {maximum}")
    return value
