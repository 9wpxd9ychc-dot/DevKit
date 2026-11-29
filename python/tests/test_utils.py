from datetime import datetime, timezone
import asyncio
import pytest
from devkit import AppConfig, dumps_json, get_bool, get_int, is_email, loads_json, parse_iso, require_non_empty, retry, to_iso, write_json, read_json, async_retry

def test_json_round_trip_and_file(tmp_path):
    value = {"hello": "мир", "count": 2}
    assert loads_json(dumps_json(value)) == value
    path = tmp_path / "nested" / "data.json"
    write_json(path, value)
    assert read_json(path) == value

def test_json_invalid_and_default():
    with pytest.raises(ValueError):
        loads_json("{")
    assert loads_json("{", default={}) == {}

def test_datetime_helpers():
    value = datetime(2026, 1, 1, tzinfo=timezone.utc)
    assert parse_iso(to_iso(value)) == value
    assert parse_iso("2026-01-01T00:00:00Z").tzinfo is not None

def test_env_parsing():
    env = {"FLAG": "yes", "COUNT": "4"}
    assert get_bool("FLAG", environ=env) is True
    assert get_int("COUNT", 0, minimum=1, environ=env) == 4
    with pytest.raises(ValueError):
        get_bool("BAD", environ={"BAD": "perhaps"})

def test_validation_and_config():
    assert is_email("dev@example.com")
    assert not is_email("not-an-email")
    assert require_non_empty(" hello ") == "hello"
    with pytest.raises(ValueError):
        require_non_empty("  ")
    assert AppConfig.from_mapping({"app_name": "demo", "debug": True}).debug

def test_retry_retries_transient_error():
    calls = {"count": 0}
    @retry(attempts=2, delay=0, exceptions=(RuntimeError,))
    def operation():
        calls["count"] += 1
        if calls["count"] == 1:
            raise RuntimeError("temporary")
        return "ok"
    assert operation() == "ok"
    assert calls["count"] == 2

def test_file_helpers_and_directory(tmp_path):
    from devkit import ensure_directory, read_text, write_text
    folder = ensure_directory(tmp_path / "created")
    target = folder / "sample.txt"
    write_text(target, "hello")
    assert read_text(target) == "hello"

def test_async_retry():
    calls = {"count": 0}
    async def operation():
        calls["count"] += 1
        if calls["count"] == 1:
            raise RuntimeError("temporary")
        return "ok"
    assert asyncio.run(async_retry(operation, attempts=2, delay=0, exceptions=(RuntimeError,))) == "ok"
    assert calls["count"] == 2
