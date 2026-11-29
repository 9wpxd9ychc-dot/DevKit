"""Small standard-library HTTP JSON client."""
from __future__ import annotations
import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from typing import Any

class HTTPRequestError(RuntimeError):
    """Raised when an HTTP request fails or returns a non-success status."""

def request_json(url: str, *, method: str = "GET", data: Any = None, headers: dict[str, str] | None = None, timeout: float = 10.0) -> Any:
    if not url.startswith(("https://", "http://")):
        raise ValueError("url must use http or https")
    payload = None if data is None else json.dumps(data).encode("utf-8")
    request_headers = {"Accept": "application/json", **(headers or {})}
    if payload is not None:
        request_headers.setdefault("Content-Type", "application/json")
    request = Request(url, data=payload, headers=request_headers, method=method.upper())
    try:
        with urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8")
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise HTTPRequestError(f"HTTP {exc.code}: {detail}") from exc
    except (URLError, TimeoutError) as exc:
        raise HTTPRequestError(str(exc)) from exc
    if not body:
        return None
    try:
        return json.loads(body)
    except json.JSONDecodeError as exc:
        raise HTTPRequestError("Response was not valid JSON") from exc
