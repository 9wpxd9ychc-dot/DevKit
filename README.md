# DevKit

**Small, practical developer utilities and copy-ready examples.** DevKit brings together Python, JavaScript, Cloudflare Workers, and Telegram bot patterns in one MIT-licensed repository.

## What is included?

- **Python** — JSON and file helpers, environment parsing, date/time, logging, validation, configuration, HTTP JSON, and retry utilities.
- **JavaScript (ES modules)** — string/object/array/date/JSON helpers, fetch JSON, and retry.
- **Cloudflare** — basic and scheduled Workers, KV, D1 schema/queries, and an approximate KV rate-limit example.
- **Telegram** — webhook templates for Cloudflare Workers (JavaScript) and WSGI (Python).
- **Quality** — unit tests, GitHub Actions CI, contribution guidance, and security notes.

## Quick start

### Python 3.11+

```bash
python -m pip install -e ".[dev]"
pytest
```

### JavaScript (Node LTS)

```bash
cd javascript
npm test
npm run check
```

### Examples

```bash
python examples/python/quickstart.py
node examples/javascript/quickstart.js
```

## Cloudflare and Telegram

Examples are starting points, not production-ready services. Read [architecture](docs/architecture.md), [security notes](docs/security.md), and the [Telegram guide](telegram/README.md). Configure secrets outside source control. No Cloudflare deployment is triggered by CI.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please include tests for behavior changes and never commit credentials.

## License

MIT — see [LICENSE](LICENSE).
