# DevKit

A practical, modular open-source toolkit for Python, JavaScript, Cloudflare Workers, and Telegram bots.

## Included

- Python 3.11+ utilities: JSON, date/time, file I/O, environment parsing, logging, retry, HTTP JSON requests, validation, and configuration.
- JavaScript ES modules: string, object, array, date, JSON, fetch, and async retry helpers.
- Cloudflare Workers, KV, D1, scheduled Worker, and approximate KV rate-limit examples.
- Python and Cloudflare Worker Telegram webhook templates using the official Bot API.
- Tests and GitHub Actions CI.

## Quick start

### Python

```bash
python -m pip install -e ".[dev]"
pytest
```

### JavaScript

```bash
cd javascript
npm test
npm run check
```

Cloudflare and Telegram examples are starting points, not production-ready services. Configure secrets outside source control, add application-specific authorization and monitoring, and review the security notes before deployment. No automatic deployment is configured.

## License

MIT. See [LICENSE](LICENSE).
