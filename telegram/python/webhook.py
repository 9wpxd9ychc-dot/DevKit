"""Minimal standard-library Telegram webhook handler example for WSGI."""
import json
import os
from urllib.request import Request, urlopen


def application(environ, start_response):
    if environ.get("REQUEST_METHOD") != "POST":
        start_response("405 Method Not Allowed", [("Content-Type", "text/plain")])
        return [b"Method not allowed"]
    secret = os.environ.get("TELEGRAM_WEBHOOK_SECRET", "")
    supplied = environ.get("HTTP_X_TELEGRAM_BOT_API_SECRET_TOKEN", "")
    if secret and supplied != secret:
        start_response("403 Forbidden", [("Content-Type", "text/plain")])
        return [b"Forbidden"]
    try:
        length = min(int(environ.get("CONTENT_LENGTH") or 0), 1024 * 1024)
        update = json.loads(environ["wsgi.input"].read(length) or b"{}")
    except (ValueError, KeyError):
        start_response("400 Bad Request", [("Content-Type", "text/plain")])
        return [b"Invalid JSON"]
    message = update.get("message") or {}
    if message.get("text") == "/start" and message.get("chat", {}).get("id"):
        token = os.environ["TELEGRAM_BOT_TOKEN"]
        body = json.dumps({"chat_id": message["chat"]["id"], "text": "Bot is online."}).encode()
        req = Request(f"https://api.telegram.org/bot{token}/sendMessage", data=body, headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=10) as response:
            response.read()
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [b"ok"]
