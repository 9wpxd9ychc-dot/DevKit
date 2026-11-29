"""Minimal typed configuration loading."""
from __future__ import annotations
from dataclasses import dataclass
from collections.abc import Mapping

@dataclass(frozen=True)
class AppConfig:
    app_name: str = "app"
    environment: str = "development"
    debug: bool = False

    @classmethod
    def from_mapping(cls, values: Mapping[str, object]) -> "AppConfig":
        name = values.get("app_name", "app")
        environment = values.get("environment", "development")
        debug = values.get("debug", False)
        if not isinstance(name, str) or not name.strip():
            raise ValueError("app_name must be a non-empty string")
        if not isinstance(environment, str) or not environment.strip():
            raise ValueError("environment must be a non-empty string")
        if not isinstance(debug, bool):
            raise TypeError("debug must be a boolean")
        return cls(name.strip(), environment.strip(), debug)
