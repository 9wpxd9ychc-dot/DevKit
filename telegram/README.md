# Telegram templates

- `javascript/bot.js`: Cloudflare Worker webhook example.
- `python/webhook.py`: minimal WSGI example.

Set `BOT_TOKEN` / `TELEGRAM_BOT_TOKEN` and a webhook secret through environment variables or platform secrets. Never place tokens in source. Configure the Telegram webhook's secret token header and HTTPS endpoint. Add authorization, logging redaction, request size limits, and error monitoring before production.
