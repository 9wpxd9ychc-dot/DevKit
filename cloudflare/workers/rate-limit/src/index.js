/**
 * Demonstration-only KV rate limiter. KV is eventually consistent, so this is
 * not a strict global quota. Use a Durable Object for strongly coordinated limits.
 */
export async function allowRequest(request, env, { limit = 60, windowSeconds = 60 } = {}) {
  const ip = request.headers.get('CF-Connecting-IP') || 'unknown';
  const bucket = Math.floor(Date.now() / (windowSeconds * 1000));
  const key = `rate:${ip}:${bucket}`;
  const current = Number((await env.RATE_LIMITS.get(key)) || '0');
  if (current >= limit) return false;
  await env.RATE_LIMITS.put(key, String(current + 1), { expirationTtl: windowSeconds * 2 });
  return true;
}
export default {
  async fetch(request, env) {
    if (!(await allowRequest(request, env))) return Response.json({ error: 'Too many requests' }, { status: 429, headers: { 'Retry-After': '60' } });
    return Response.json({ ok: true });
  },
};
