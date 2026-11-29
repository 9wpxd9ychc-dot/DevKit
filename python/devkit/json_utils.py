"""Safe JSON serialization helpers."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

def loads_json(value: str, *, default: Any = None) -> Any:
    try:
        return json.loads(value)
    except (TypeError, json.JSONDecodeError):
        if default is not None:
            return default
        raise

def dumps_json(value: Any, *, pretty: bool = False) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2 if pretty else None, allow_nan=False)

def read_json(path: str | Path, *, default: Any = None) -> Any:
    try:
        return loads_json(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        if default is not None:
            return default
        raise

def write_json(path: str | Path, value: Any, *, pretty: bool = True) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(dumps_json(value, pretty=pretty) + "\n", encoding="utf-8")
