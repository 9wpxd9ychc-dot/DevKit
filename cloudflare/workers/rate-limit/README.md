# Approximate KV rate limiter

This sample demonstrates a simple per-key counter. Cloudflare KV is eventually consistent and concurrent writes can race, so this is not a strict security boundary. For robust per-user limits use Durable Objects or Cloudflare's managed rate limiting.
