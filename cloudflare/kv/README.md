# Cloudflare KV example

KV is suitable for globally distributed, eventually consistent key-value data. Bind a namespace as `CACHE` in Wrangler. Use `env.CACHE.get(key, 'json')` to read JSON and `env.CACHE.put(key, JSON.stringify(value))` to write it. Validate payload sizes and authorization before exposing write operations publicly. See the [Cloudflare KV docs](https://developers.cloudflare.com/kv/).
