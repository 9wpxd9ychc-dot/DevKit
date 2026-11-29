# Security notes

- Never commit bot tokens, API keys, passwords, private URLs, or production environment files.
- Use Cloudflare Worker secrets (`wrangler secret put NAME`) for credentials.
- Validate webhook secret headers and reject invalid requests.
- Validate and limit request bodies before parsing or storing them.
- Use parameterized D1 statements (`prepare().bind(...)`); never concatenate untrusted input into SQL.
- A KV-backed rate limiter is approximate because KV is eventually consistent. Use Durable Objects or a dedicated rate-limiting service when strict coordination is required.
- Apply authorization to every sensitive operation; a secret webhook path alone is not user authorization.
- Review third-party dependencies and permissions before production use.
