"""Tiny example using DevKit helpers."""
from devkit import dumps_json, require_non_empty

payload = {"project": require_non_empty("DevKit"), "ready": True}
print(dumps_json(payload))
